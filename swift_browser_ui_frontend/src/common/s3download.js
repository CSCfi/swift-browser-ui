// Functions for handling s3 download worker communication

/*
Download file list:
{
    bucket: string,
    key: string,
    header: string,
    orderNumber: number,
    size: number,
    uuid: string,  // Unique identifier for the download session
}

The download will be finished after all list elements have been shifted
and consumed.
*/

import {
  DEV,
  ensureObjectSizes,
  timeout,
  UNENCRYPTED_FILE,
} from "./globalFunctions";
import {
  getUploadEndpoint,
  signedFetch,
} from "./api";
import { awsListObjects, ensureCollaborateAccessPolicy } from "./s3commands";

export default class S3DownloadSocket {
  constructor(
    active, // project id
    project = "", // project name
    store, // shared pinia store
    t, // i18n bindings
    s3access,
    s3secret,
    s3endpoint,
  ) {
    this.active = active;
    this.project = project;
    this.$store = store;
    this.$t = t;
    this.s3access = s3access;
    this.s3secret = s3secret;
    this.s3endpoint = s3endpoint;

    this.downloadFinished = true;
    this.totalSize = 0;
    this.totalCompleted = 0;

    this.useServiceWorker = "serviceWorker" in navigator
      && window.showSaveFilePicker === undefined;
    if (this.useServiceWorker) {
      console.log("Registering download script as service worker");
      let workerUrl = new URL("/s3downworker.js", document.location.origin);
      navigator.serviceWorker.register(workerUrl).then(reg => {
        reg.update();
      }).catch((err) => {
        console.error("Failed to register the service worker.");
        console.error(err);
      });
      this.downWorker = undefined;
    } else if (window.showSaveFilePicker !== undefined) {
      if (DEV) {
        // Load the workers from frontend work directory when in
        // development mode
        this.downWorker = new Worker("/s3downworker.js");
      } else {
        // In production worker is defined in the static folder
        this.downWorker = new Worker("/static/s3downworker.js");
      }
      console.log("Created a conventional worker for downloads.");
    } else {
      console.error("Could not register a worker for download.");
      console.warn("Decrypted downloads are not available.");
    }

    this.toastMessage = {
      duration: 6000,
      persistent: false,
      progress: false,
    };

    // Add message handler for the download worker
    let handleDownloadWorker = (e) => {
      switch(e.data.eventType) {
        case "runtimeInitialized":
          console.log("Download worker initialized Webassembly runtime.");
          break;
        case "s3ClientCreated":
          console.log("Download worker created an S3 client session.");
          break;
        case "getHeaders":
          console.log(`Socket got call to retrieve headers for bucket ${e.data.bucket} files: ${e.data.files}`);
          if (this.$store.downloadCount >= 0) {
            console.log("Overriding existing download progress with the new one.");
            this.$store.eraseDownloadProgress();
          }
          this.$store.addDownload();
          this.getHeaders(
            e.data.id,
            e.data.bucket,
            e.data.files,
            e.data.pubkey,
            e.data.ownerName,
          ).then(() => {
            if (this.useServiceWorker) {
              this.$store.removeDownload();
              this.$store.toggleDownloadNotification(false);
            } else {
              if (this.$store.downloadProgress === undefined) {
                this.$store.updateDownloadProgress(0);
              }
            }
            console.log(`Got headers for download in bucket ${e.data.bucket}`);
          }).catch(err => {
            console.error("Error getting headers:");
            console.error(err);

            if (this.useServiceWorker) {
              navigator.serviceWorker.ready.then((reg) => {
                reg.active.postMessage({
                  command: "abort",
                  reason: "error",
                });
              });
            }
            else {
              this.downWorker.postMessage({
                command: "abort",
                reason: "error",
              });
            }
          });
          break;
        case "downloadStarted":
          console.log(`Started download in ${e.data.bucket}`);
          if (this.useServiceWorker) {
            this.downloadFinished = false;
            let downloadUrl = undefined;
            if (e.data.archive) {
              downloadUrl = new URL(
                `/archive/${e.data.id}/${e.data.bucket}.tar`,
                document.location.origin,
              );
            } else {
              downloadUrl = new URL(
                `/file/${e.data.id}/${e.data.bucket}/${e.data.path}`,
                document.location.origin,
              );
            }
            console.log("Download url:", downloadUrl);
            window.open(downloadUrl, "_blank");
          }
          break;
        case "downloadProgressing":
          if (this.useServiceWorker) {
            navigator.serviceWorker.ready.then(async(reg) => {
              while (!this.downloadFinished) {
                // Keep the service worker awake while downloading
                reg.active.postMessage({
                  command: "keepDownloadProgressing",
                });
                await timeout(10000);
              }
            });
          }
          break;
        case "notDecryptable":
          console.warn(`Could not decrypt files in bucket ${e.data.bucket}: ${e.data.undecryptable}`);
          // Don't show alert if only migration report undecryptable (unencrypted)
          const undecryptableFiles = e.data.undecryptable.filter(file => file != UNENCRYPTED_FILE);
          if (undecryptableFiles.length) {
            document.querySelector("#decryption-toasts").addToast(
              {
                ...this.toastMessage,
                type: "warning",
                message: this.$t("message.notDecryptable"),
              },
            );
          }
          break;
        case "abort":
          this.$store.setDownloadAbortReason(e.data.reason);
          this.$store.setHeadersTotal(0);
          this.$store.setHeadersProcessed(0);
          if (!this.useServiceWorker) {
            this.$store.removeDownload(true);
            this.$store.eraseDownloadProgress();
          }
          break;
        case "progress":
          this.$store.updateDownloadProgress(e.data.progress);
          break;
        case "finished":
          console.log(`Finished a download in bucket ${e.data.bucket}`);
          if (!this.useServiceWorker) {
            if (this.$store.downloadCount === 1) {
              this.$store.updateDownloadProgress(1);
              this.downWorker.postMessage({
                command: "clear",
              });
              console.log("Clearing download progress interval");
            }
            this.$store.removeDownload();
          }
          else {
            this.downloadFinished = true;
          }
          break;
        case "log":
          // Use same console instance
          console.log(e.data.msg);
          break;
      }
    };

    this.handleDownloadWorker = handleDownloadWorker;

    if (this.useServiceWorker) {
      navigator.serviceWorker.addEventListener(
        "message",
        handleDownloadWorker,
      );
    } else if (window.showSaveFilePicker !== undefined) {
      this.downWorker.onmessage = handleDownloadWorker;
    }

    // Initialize the S3 client
    if (this.useServiceWorker) {
      navigator.serviceWorker.ready.then((reg) => {
        reg.active.postMessage({
          command: "createS3Client",
          access: this.s3access,
          secret: this.s3secret,
          endpoint: this.s3endpoint,
        });
      });
    } else if (window.showSaveFilePicker !== undefined) {
      this.downWorker.postMessage({
        command: "createS3Client",
        access: this.s3access,
        secret: this.s3secret,
        endpoint: this.s3endpoint,
      });
    }
  }

  async getHeaders(uuid, bucket, fileList, pubkey, ownerName) {
    let headers = {};

    // Retrieve the bucket objects
    let bucketFiles = await awsListObjects(bucket);
    if (bucketFiles.length == 0) {
      throw new Error(`No objects for bucket ${bucket}, aborting`);
    }

    // If files are specified, use only the specified file listing
    if (fileList.length >= 1) {
      bucketFiles = bucketFiles.filter(
        item => fileList.includes(item.name),
      );
    }

    // Swift objects don't have a size on S3 side before retrieval
    // Run function to check legacy object sizes for listing
    bucketFiles = await ensureObjectSizes(bucket, bucketFiles);

    // Store total amount of required headers to display header progress
    this.$store.setHeadersTotal(bucketFiles.length);

    // Get an UUID for the header retrieval key to prevent clashing with other
    // ongoing download or copy sessions
    let keyUUID;
    if (crypto.randomUUID !== undefined) {
      keyUUID = crypto.randomUUID();
      console.log(`Using ${keyUUID} as key name for the duration of header retrieval.`);
    } else {
      console.log("Crypto unavailable, falling back to default key name.");
    }

    let whitelistPath = `/cryptic/${this.project}/whitelist`;
    let upInfo = await getUploadEndpoint(
      this.active,
      this.project,
      bucket,
    );
    await signedFetch(
      "PUT",
      this.$store.uploadEndpoint,
      whitelistPath,
      pubkey,
      {
        flavor: "crypt4gh",
        session: upInfo.id,
        ...(keyUUID !== undefined ? {key_name: keyUUID} : {}),
      },
    );

    let headersRetrieved = 0;

    for (const file of bucketFiles) {
      // Get the file header
      let header = await signedFetch(
        "GET",
        this.$store.uploadEndpoint,
        `/header/${this.project}/${bucket}/${file.name}`,
        undefined,
        {
          session: upInfo.id,
          owner: ownerName,
          ...(keyUUID !== undefined ? {key_name: keyUUID} : {}),
        },
      );
      header = await header.text();

      headers[file.name] = {
        header: Uint8Array.from(atob(header), c => c.charCodeAt(0)),
        size: file.bytes,
      };

      headersRetrieved++;
      this.$store.setHeadersProcessed(headersRetrieved);
    }

    await signedFetch(
      "DELETE",
      this.$store.uploadEndpoint,
      whitelistPath,
      undefined,
      {
        session: upInfo.id,
        ...(keyUUID !== undefined ? {key_name: keyUUID}: {}),
      },
    );

    if (!this.useServiceWorker) {
      this.downWorker.postMessage({
        command: "addHeaders",
        id: uuid,
        bucket: bucket,
        headers: headers,
      });
    } else {
      navigator.serviceWorker.ready.then(reg => {
        reg.active.postMessage({
          command: "addHeaders",
          id: uuid,
          bucket: bucket,
          headers: headers,
        });
      });
    }
  }

  cancelDownload() {
    this.downWorker.postMessage({ command: "abort", reason: "cancel" });
    console.log("Cancel direct downloads");
  }

  async addDownload(
    bucket,
    objects,
    owner = "",
    test = false,
  ) {
    // Before adding the download, ensure that we have retained access as the owner
    if (!owner) {
      console.log("Not downloading from shared bucket, ensure owner access is retained.");
      try {
        await ensureCollaborateAccessPolicy(bucket);
      } catch {
        console.error(`Could not retain access in bucket ${bucket}`);

        document.querySelector("#decryption-toasts").addToast(
          {
            ...this.toastMessage,
            type: "error",
            message: this.$t("message.download.noRetain"),
          },
        );

        return;
      }

      // Preserve owner access to segments
      try {
        await ensureCollaborateAccessPolicy(`${bucket}_segments`);
      } catch {
        console.warn(`Could not ensure access to ${bucket}_segments, bucket might not exist`);
      }
    }


    // get random id
    const sessionId = window.crypto.randomUUID();

    console.log(
      `Beginning download session ${sessionId}: bucket ${bucket}, `
      + `${objects.length ? `${objects.length} object(s)` : "whole bucket"}, `
      + `${owner ? `shared from ${owner}` : "own bucket"}, `
      + `${this.useServiceWorker ? "service worker" : "direct"} download`,
    );

    let ownerName = "";
    if (owner) {
      let ids = await this.$store.sharingClient.projectCheckIDs(owner);
      ownerName = ids.name;
      console.log("Retrieved owner name for download");
    }

    let fileHandle = undefined;
    if (objects.length == 1) {
      // Download directly into the file if available.
      // Otherwise, use streaming + ServiceWorker
      if (!this.useServiceWorker) {
        const fileName = objects[0].replace(".c4gh", "");

        if (test) {
          // OPFS root for direct download e2e testing
          const testDirHandle = await navigator.storage.getDirectory();
          fileHandle =
            await testDirHandle.getFileHandle(fileName, { create: true });
        } else {
          // Match the file identifier
          const fident = objects[0].replace(".c4gh", "")
            .match(/(?<!^)\.[^.]{1,}$/g);
          const opts = {
            suggestedName: fileName,
          };

          if (fident) {
            opts.types = [
              {
                description: "Generic file",
                accept: {
                  "application/octet-stream": [fident],
                },
              },
            ];
          }
          fileHandle = await window.showSaveFilePicker(opts);
        }

        console.log(`Posting file ${fileName} to download worker`);
        this.downWorker.postMessage({
          command: "downloadFile",
          id: sessionId,
          bucket: bucket,
          file: objects[0],
          handle: fileHandle,
          owner: owner,
          ownerName: ownerName,
          test: test,
        });

        console.log(`Posted file ${fileName} to download worker`);
      } else {
        console.log("Instructing ServiceWorker to add a file to the downloads.");
        navigator.serviceWorker.ready.then(reg => {
          reg.active.postMessage({
            command: "downloadFile",
            id: sessionId,
            bucket: bucket,
            file: objects[0],
            owner: owner,
            ownerName: ownerName,
          });
        });
      }
    } else {
      // Download directly into the archive if available.
      // Otherwise stream the download via ServiceWorker.
      if (!this.useServiceWorker) {
        const fileName = `${bucket}_download.tar`;
        if (test) {
          // OPFS root for direct download e2e testing
          const testDirHandle = await navigator.storage.getDirectory();
          fileHandle =
            await testDirHandle.getFileHandle(fileName, { create: true });
        } else {
          fileHandle = await window.showSaveFilePicker({
            suggestedName: fileName,
            types: [
              {
                description: "Tar archive (uncompressed)",
                accept: {
                  "application/x-tar": [".tar"],
                },
              },
            ],
          });
        }
        console.log("Posting files to download worker");
        this.downWorker.postMessage({
          command: "downloadFiles",
          id: sessionId,
          bucket: bucket,
          files: objects.length < 1 ? [] : objects,
          handle: fileHandle,
          owner: owner,
          ownerName: ownerName,
          test: test,
        });
      } else {
        console.log("Instructing ServiceWorker to add files to the downloads.");
        navigator.serviceWorker.ready.then(reg => {
          reg.active.postMessage({
            command: "downloadFiles",
            id: sessionId,
            bucket: bucket,
            files: objects.length < 1 ? [] : objects,
            owner: owner,
            ownerName: ownerName,
          });
        });
      }
    }
  }
}
