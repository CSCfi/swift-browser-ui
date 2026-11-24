<template>
  <!-- Footer options needs to be in CamelCase,
  because csc-ui wont recognise it otherwise. -->
  <c-data-table
    v-if="paginationReady"
    id="container-table"
    data-testid="container-table"
    :data.prop="containers"
    :headers.prop="headers"
    :pagination.prop="disablePagination ? null : paginationOptions"
    :hide-footer="disablePagination"
    :footerOptions.prop="footerOptions"
    :no-data-text="getEmptyText()"
    :sort-by="sortBy"
    :sort-direction="sortDirection"
    external-data
    @paginate="getPage"
    @sort="onSort"
  />
</template>

<script>
import {
  checkIfItemIsLastOnPage,
  getPaginationOptions,
  sortObjects,
  truncate,
} from "@/common/tableFunctions";
import {
  mdiTrayArrowDown,
  mdiShareVariantOutline,
  mdiDotsHorizontal,
  mdiPail,
} from "@mdi/js";
import {
  toggleCopyBucketModal,
  addErrorToastOnMain,
  checkAndAddBucketCors,
  checkBucketBreaksS3,
} from "@/common/globalFunctions";
import {
  deleteStaleShares,
} from "@/common/share";
import {
  awsDeleteBucket,
  awsDeleteObjects,
  awsListObjects,
  checkBucketEmpty,
} from "@/common/s3commands";
import { updatePaginationOptions } from "@/common/idbFunctions";

export default {
  name: "ContainerTable",
  props: {
    conts: {
      type: Array,
      default: () => {return [];},
    },
    disablePagination: {
      type: Boolean,
      default: false,
    },
  },
  data() {
    return {
      containers: [],
      direction: "asc",
      footerOptions: {
        itemsPerPageOptions: [5, 10, 25, 50, 100],
      },
      paginationOptions: {},
      sortBy: "name",
      sortDirection: "asc",
    };
  },
  computed: {
    locale () {
      return this.$i18n.locale;
    },
    active() {
      return this.$store.active;
    },
    newBucket() {
      return this.$store.newBucket;
    },
    paginationReady() {
      return this.disablePagination || !!this.paginationOptions?.itemsPerPage;
    },
  },
  watch: {
    disablePagination() {
      this.getPage();
    },
    conts() {
      if (this.conts.length && this.paginationReady) {
        this.getPage();
      }
    },
    async locale() {
      this.setHeaders();
      await this.setPagination();
      this.getPage();
    },
    "paginationOptions.itemsPerPage": async function (newVal, oldVal) {
      if (oldVal && newVal) {
        await updatePaginationOptions({ itemsPerPage: newVal });
      }
    },
  },
  async created() {
    this.setHeaders();
    await this.setPagination();
  },
  methods: {
    getPage (event) {
      if (!this.paginationReady) {
        return;
      }
      if (this.newBucket) {
        if (event?.detail?.currentPage > 1) {
          // Moving from page 1, remove highlight
          this.$store.setNewBucket("");
        } else {
          // Move to page 1 to highlight new bucket
          this.paginationOptions.currentPage = 1;
        }
      }

      let offset = 0;
      let limit = this.conts?.length;

      if (!this.disablePagination || this.conts?.length > 500) {
        offset =
          this.paginationOptions.currentPage
          * this.paginationOptions.itemsPerPage
          - this.paginationOptions.itemsPerPage;

        limit = this.paginationOptions.itemsPerPage;
      }

      const getSharedStatus = (bucketSharing) => {
        let status = "";
        if (bucketSharing === "sharing") status = this.$t("message.table.sharing");
        else if (bucketSharing === "shared") status = this.$t("message.table.shared");
        return status;
      };

      const mappedContainers = this.conts;
      let containersPage = [];
      sortObjects(mappedContainers, this.sortBy, this.sortDirection);

      if (this.newBucket) {
        const idx = mappedContainers.findIndex(c => c.name === this.newBucket);
        if (idx > 0) {
          mappedContainers.unshift(mappedContainers.splice(idx, 1)[0]);
        }
      }

      mappedContainers
        .slice(offset, offset + limit).map((
          item,
        ) => {
          const status = this.getBucketStatus(item.recommendedAction);
          const incompatible = checkBucketBreaksS3(item.name);
          containersPage.push({
            name: {
              children: [
                {
                  value: "",
                  component: {
                    tag: "c-icon",
                    params: {
                      path: mdiPail,
                      color: "var(--c-primary-600)",
                      size: "18",
                    },
                  },
                },
                {
                  value: truncate(item.name),
                  component: {
                    tag: "c-link",
                    params: {
                      href: "javascript:void(0)",
                      style: {
                        "--c-link-color": "var(--c-tertiary-700)",
                        "--c-link-hover": "none",
                        marginLeft: "1rem",
                      },
                      onClick: () => {
                        if(item.owner) {
                          this.$router.push({
                            name: "SharedObjects",
                            params: {
                              container: item.name,
                              owner: item.owner,
                            },
                          });
                        } else {
                          this.$router.push({
                            name: "ObjectsView",
                            params: {
                              container: item.name,
                            },
                          });
                        }
                      },
                    },
                  },
                },
              ],
            },
            sharing: {
              value: getSharedStatus(item.sharing),
            },
            conversionNeed: status ? {
              value: status.value,
              component: {
                tag: "c-status",
                params: {
                  type: status.type,
                },
              },
            } : { value: null },
            actions: {
              value: null,
              sortable: null,
              children: [
                {
                  value: "",
                  component: {
                    tag: "c-button",
                    params: {
                      testid: "download-container",
                      text: true,
                      size: "small",
                      onClick: ({ event }) => {
                        this.handleDownloadClick(
                          item.name,
                          item.owner ? item.owner : "",
                          event.isTrusted,
                        );
                      },
                      target: "_blank",
                      disabled: (
                        (item.owner && item.accessRights?.length === 0) ||
                        incompatible
                      ),
                    },
                  },
                  children: [
                    {
                      value: "",
                      component: {
                        tag: "c-icon",
                        params: {
                          path: mdiTrayArrowDown,
                          size: "18",
                        },
                      },
                    },
                    {
                      value: this.$t("message.download.download"),
                      component: {
                        tag: "span",
                      },
                    },
                  ],
                },
                // Share button is disabled for Shared (with you) buckets
                {
                  value: "",
                  component: {
                    tag: "c-button",
                    params: {
                      testid: "share-container",
                      text: true,
                      size: "small",
                      onClick: () =>
                        this.onOpenShareModal(item.name),
                      onKeyUp: (event) => {
                        if(event.keyCode === 13)
                          this.onOpenShareModal(item.name);
                      },
                      disabled: item.owner || incompatible,
                    },
                  },
                  children: [
                    {
                      value: "",
                      component: {
                        tag: "c-icon",
                        params: {
                          path: mdiShareVariantOutline,
                          size: "18",
                        },
                      },
                    },
                    {
                      value: this.$t("message.share.share"),
                      component: {
                        tag: "span",
                      },
                    },
                  ],
                },
                {
                  value: null,
                  component: {
                    tag: "c-menu",
                    params: {
                      custom: true,
                      items: (item.owner && item.accessRights?.length === 0) || incompatible ? [] :[
                        {
                          name: this.$t("message.copy"),
                          action: () => {
                            this.handleCopyClick(item.name, item.owner);
                            const menuItems = document
                              .querySelector("c-menu-items");
                            menuItems.addEventListener("keydown", (e) => {
                              if (e.key === "Enter") {
                                this.handleCopyClick(
                                  item.name, item.owner,
                                );
                              }
                            });
                          },
                        },
                        {
                          name: this.$t("message.delete"),
                          action: () => this.handleDeleteClick(item.name),
                          disabled: item.owner,
                        },
                      ],
                    },
                  },
                  children: [
                    {
                      value: "",
                      component: {
                        tag: "c-button",
                        params: {
                          text: true,
                          size: "small",
                          disabled: (item.owner &&
                            item.accessRights?.length === 0) || incompatible,
                        },
                      },
                      children: [
                        {
                          value: "",
                          component: {
                            tag: "c-icon",
                            params: {
                              path: mdiDotsHorizontal,
                              size: "18",
                            },
                          },
                        },
                        {
                          value: this.$t("message.options"),
                          component: {
                            tag: "span",
                          },
                        },
                      ],
                    },
                  ],
                },
              ],
            },
          });
        });

      this.containers = containersPage;

      this.paginationOptions = {
        ...this.paginationOptions,
        itemCount: mappedContainers.length,
      };
    },
    onSort(event) {
      this.$store.setNewBucket("");

      this.sortBy = event.detail.sortBy;
      this.sortDirection = event.detail.direction;

      this.getPage();
    },
    setHeaders() {
      this.headers = [

        {
          key: "name",
          value: this.$t("message.table.name"),
          sortable: true,
          width: "40%",
        },
        {
          key: "sharing",
          value: this.$t("message.table.shared_status"),
          sortable: false,
        },
        {
          key: "conversionNeed",
          value: this.$t("message.table.conversion_need"),
          sortable: false,
        },
        {
          key: "actions",
          align: "end",
          justify: "end",
          value: null,
          sortable: false,
          ariaLabel: "test",
        },
      ];
    },
    setPagination: async function () {
      const paginationOptions = await getPaginationOptions(this.$t);
      this.paginationOptions = paginationOptions;
    },
    ensureBucketState: async function (bucket, shouldBeEmpty, errorMsg) {
      // There is no CORS check on bucket list fetch, only share sync
      // Make sure it is in place before fetching objects
      await checkAndAddBucketCors(this.active.id, bucket);
      // Make sure segments CORS is added for bucket deletion and sharing
      await checkAndAddBucketCors(this.active.id, `${bucket}_segments`);
      const isEmpty = await checkBucketEmpty(bucket);
      if (isEmpty === shouldBeEmpty) {
        return true;
      }
      addErrorToastOnMain(errorMsg);
      return false;
    },
    handleDeleteClick: async function (bucket) {
      // Show error if attempting to delete a non-empty bucket
      const bucketEmpty = await this.ensureBucketState(
        bucket, true, this.$t("message.container_ops.deleteEmpty"));
      if (!bucketEmpty) return;
      else { // Delete empty bucket without confirmation
        awsDeleteBucket(bucket).then(async() => {
          // In case the bucket has a legacy segments bucket still in
          // existence we should take care of that as well
          const segmentsBucket = `${bucket}_segments`;

          // List and delete all segment objects matching the deleted bucket.
          try {
            const segmentObjList = await awsListObjects(segmentsBucket);
            if (segmentObjList?.length) {
              const objectNames = segmentObjList.map((obj) => obj.name);
              await awsDeleteObjects(segmentsBucket, objectNames);
            }
            // Finally delete the segments bucket
            await awsDeleteBucket(segmentsBucket);
          } catch (e) {
            console.error(`Failed to delete ${segmentsBucket}: `, e);
          }

          document.querySelector("#container-toasts").addToast(
            { progress: false,
              type: "success",
              message: this.$t("message.container_ops.deleteSuccess")},
          );
          this.$emit("delete-container", bucket);
          // Delete stale shares if the deleted bucket
          // was shared with other projects
          const sharedDetails = await this.$store.sharingClient.getShareDetails(
            this.$route.params.project,
            bucket,
          );
          if (sharedDetails.length) await deleteStaleShares(this.active.id, bucket);
        }).catch(() => {
          document.querySelector("#container-toasts").addToast(
            { progress: false,
              type: "error",
              message: this.$t("message.container_ops.deleteFail")},
          );
        });
      }
      this.paginationOptions.currentPage =
        checkIfItemIsLastOnPage({
          currentPage:
            this.paginationOptions.currentPage,
          itemsPerPage:
            this.paginationOptions.itemsPerPage,
          itemCount:
            this.paginationOptions.itemCount - 1,
        });
    },
    handleDownloadClick: async function(container, owner, eventTrusted) {
      // Don't attempt to download an empty bucket
      const bucketHasContent = await this.ensureBucketState(
        container, false, this.$t("message.container_ops.downloadNotEmpty"));
      if (!bucketHasContent) {
        console.log(`Cannot download empty bucket ${container}`);
        return;
      }

      //add test param to test direct downloads
      //by using origin private file system (OPFS)
      //automated testing creates untrusted events
      const test = eventTrusted === undefined ? false : !eventTrusted;

      this.$store.s3download.addDownload(
        container,
        [],
        owner,
        test,
      ).then(() => {
        console.log(`Started downloading all objects from container ${container}`);
      }).catch((error) => {
        console.error(`Error adding a bucket download for ${container}:`);
        console.error(error);
        addErrorToastOnMain(this.$t("message.download.error"));
      });
    },
    getEmptyText() {
      if (this.$route.name == "SharedFrom") {
        return this.$t("message.emptyProject.sharedFrom");
      }

      if (this.$route.name == "SharedTo") {
        return this.$t("message.emptyProject.sharedTo");
      }

      return this.$t("message.emptyProject.all");
    },
    onOpenShareModal(itemName) {
      this.$store.toggleShareModal(true);
      this.$store.setBucketName(itemName);
    },
    handleCopyClick: async function(bucket, owner) {
      // Don't attempt to copy an empty bucket
      const bucketHasContent = await this.ensureBucketState(
        bucket, false, this.$t("message.container_ops.copyNotEmpty"));
      if (!bucketHasContent) return;

      owner
        ? toggleCopyBucketModal(bucket, owner)
        : toggleCopyBucketModal(bucket);
    },
    getBucketStatus: function(statusNum) {
      if (statusNum === 2) {
        return { type: "error", value: this.$t("message.table.urgent_label") };
      }
      if (statusNum === 1) {
        return { type: "warning", value: this.$t("message.table.end_of_year_label") };
      }
    },
  },
};
</script>
