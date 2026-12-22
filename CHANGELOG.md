# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Calendar Versioning](https://calver.org/).

## [Unreleased]

## [2026.12.2] - 2026-12-22

### Security

- Remove logging of headers being pushed to vault (#1422)

## [2026.12.1] - 2026-12-21

### Security

- Updated to 3.25 Alpine version on Python docker images

### Changed

- (users) Updated conversion need tag text (#1426)
- Reduced excessive bucket name validation requests (#1425)

### Added

- Added bucket copy tests

### Removed

- Clean up old upload implementation leftovers in upload service and outdated tests

## [2026.12.0] - 2026-12-04

### Removed

- Removed jest (#1407)
- Remove v2 upload/download implementation and msgpack (#1407)

### Security

- Update Docker image Python version and specify pip version due to vulnerabilities

### Changed

- Update Cypress package and remove Cypress cloud package (#1407)

### Fixed

- Fix unreadable S3 command names in logs (#1420)
- Removed failing swift download function for unencrypted objects (#1419)
- Fixed and improved error logging (#1418)

## [2026.11.0] - 2026-11-05

### Changed

- bumped certifi version
- bumped python and node images for dockerfiles
- migrated pipelines to new runners
- major changes to triggering build pipeline downstream

### Fixed

- `nftw_function_ptr` local definition in stub library contained incorrect call signature
- WASM sources now contain required stub imports in `upcommon.c` and `upinit.c`

## [2026.10.1] - 2026-10-29

### Fixed

- Fix segments buckets' multi-object deletion
- Fix segments buckets' CORS issue in container and object views in addition to share sync (#1405)
- Ensure bucket owner access is preserved whilst sharing the bucket (#1402)
- (users) issue where conversion status only updated after opening bucket once

### Changed

- Updated development vault image version (#1404)

## [2026.10.0] - 2026-10-02

### Changed

- downgrade idpyoidc from `5.0.0` to `4.1.0` to fix a JSON parsing bug

## [2026.9.4] - 2026-09-24

## [2026.9.3] - 2026-09-24

### Fixed

- (users) upload API no longer fails when retrieving another project's public key for `sd-lock-util`
- flip the semantics of checking project tokens when retrieving another project's public key

## [2026.9.2] - 2026-09-24

### Fixed

- Fix converted bucket status shown as not converted

## [2026.9.1] - 2026-09-23

### Security

- (admins) UI no longer logs sensitive session information when log level is `INFO`
- UI no longer logs sensitive session information when log level is `INFO`

### Removed

- (users) sharing of urgent buckets

### Fixed

- Fixed shared bucket object view stuck on loader after deletion (#1375)
- Fixed uploads to shared buckets failing (#1376)
- Fixed incorrect conversion need status on shared buckets (#1374)

## [2026.9.0] - 2026-09-01

### Changed

- Updated new version date (#1361)

## [2026.8.3] - 2026-08-21

### Fixed

- (admins) add version update hint to automatically bump package version on release
- (users) add version update hint to automatically bump package version on release
- add version update hint to automatically bump package version on release

## [2026.8.2] - 2026-08-20

### Changed

- Undo non-urgent conversion status text #1353 change

## [2026.8.1] - 2026-08-20

### Fixed

- Fixed unintended bucket share fail notification showing (#1358)

### Security

- (users) Prevent authenticated users from forging signatures with a valid session allowing them to access cross-project resources in API.
- Prevent authenticated users from forging signatures with a valid session allowing them to access cross-project resources in API.

## [2026.8.0] - 2026-08-11

### Fixed

- Fixed bucket table not updating after the sharing sync (#1331)
- Throttle running the sharing sync (#1355)
- Fixed bucket name uniqueness check (#1357)

### Added

- (users) Added the option to export session logs (#1354)

## [2026.7.0] - 2026-07-28

### Changed

- Persist itemsPerPage selection on tables (#1336)
- (users) Updated non-urgent conversion status text (#1353)
- multiple small compatibility fixes in Makefile for MacOS

### Added

- more comprehensive documentation and running instructions using make
- force `CI=true` when running pnpm in scripts
- pnpm platform file for build script whitelist
- frontend build cleanup and rebuild when building the docker images
- nssdb initialization as default in `Dockerfile-chrome`

### Fixed

- Fix display options not persisting on bucket table (#1305)
- Fixed folder deletion via selection (#1350)

## [2026.6.0] - 2026-06-03

### Fixed

- Fixed migration report download and hide unnecessary alert (#1347)
- Trim whitespace for API key name text field (#1344)
- Fix shares not removed from Vault whitelist when bucket is deleted (#1343)

## [2026.5.0] - 2026-05-12

### Changed

- Update csc-ui to v3

## [2026.4.6] - 2026-04-30

### Added

- (users) Added an alert about shares from v2 missing in v3 (#1342)

### Fixed

- Fixed a flash of default-type alert

## [2026.4.5] - 2026-04-24

### Changed

- (users) Disable share modal opening for incompatible buckets (#1339)

## [2026.4.4] - 2026-04-23

### Changed

- (users) Disable failing bucket actions on incompatible legacy buckets (#1306)

### Fixed

- (users) Expand the check for incompatible legacy buckets (#1337)

## [2026.4.3] - 2026-04-14

### Security

- (admins) allow SD Connect to use stale ciphers for LDAP connection
- allow SD Connect to use stale ciphers for LDAP connection

## [2026.4.2] - 2026-04-14

### Added

- the runner API header retrieval and whitelist operations are now aware of the whitelisted key name
- (users) Display project numbers in shareID input field (#1332)
- (users) Display project numbers in ShareModal table (#1209)
- (users) Added conversion need status column and alerts (#1315)

### Fixed

- triggering downstream image build pipeline
- (users) the whitelisted keys now use unique names and can no longer collide when multiple download sessions are open.
- (users) Fix persistent bucket loader when there are no buckets in project (#1327)
- Fix ACL sync getting interrupted on async errors (#1330)

## [2026.4.1] - 2026-04-08

### Fixed

- (users) broken advanced encryption options are no longer visible in the UI.

## [2026.4.0] - 2026-04-07

### Fixed

- Fix duplicate share error and preserve correct rights during ACL sync (#1298)

## [2026.3.1] - 2026-03-31

### Fixed

- (users) Fixed drag-and-drop folder upload (#1326)

### Changed

- prune newlines from vault exception reason fields to allow errors correctly bubble through

## [2026.3.0] - 2026-03-04

### Changed

- (users) API tokens are now valid for a week instead of one day
- API tokens are now valid for a week instead of one day
- refactored oidcrp out in favor of idpy-oidc
- Migrated from Vuex to Pinia state management store (#1294)
- update dev vault from 1.19 to 1.21
- Replaced singular object deletion with batch deletion
- Moved bucket data fetching and enrichment to Containers component
- pin `setuptools` version by default to prevent builds breaking.
- readme to be up to date and compliant with the team readme standard
- .env.test to be up to date
- (users) Updated copy toast text
- (admins) UI deployment now needs vault client credentials configured for copying headers
- add a placeholder active file to store earlier in the upload preparation process
- upload modal start check is delayed more
- reduce header simultaneous request limit from 32 to 8
- filter out the bucket policy statements in ACL sync that don't match `GrantSDConnectSharedAccessToProject`
- Bucket table UI updated
- Hide showTimestamp option from bucket view
- Do not overwrite indexedDB container data on each container update
- Bucket size, item count, last modified moved to object view to avoid fetching objects in container view
- add `.docker-volumes` to `.dockerignore` to reduce image build context size if there's a lot of test data
- Reorganize /common files for clarity
- dev browser now opens directly into the UI address
- Reorganized s3client initialization and wrapped frontend s3 commands (#1273)

### Fixed

- issue where makefile fails if .docker-volumes folder is owned by root
- Fixed Delete modal allowing multiclicks
- Fixed shared with view permission bucket appearing empty to receiver
- Fix missing import
- (users) upload should no longer be incorrectly flagged as failed due to a slow start
- (users) Uploading too quickly after refresh or login on a slow connection should no longer be possible, as upload button is disabled until upload works
- (users) bucket ownership retention share no longer shows up as a shared bucket
- Copy progress stuck (#1300)
- Fix bucket count not resetting to zero after object deletion
- (admins) missing project id-name mapping prevented deletion from finishing, leading to the "delete access" confirmation to not close after deletion
- (admins) incorrect referred ID leading to share deletion not working properly
- (users) deleted shares no longer reappear after refresh
- missing project id-name mapping prevented deletion from finishing, leading to the "delete access" confirmation to not close after deletion
- incorrect referred ID leading to share deletion not working properly
- (users) implicit project no longer causes share recipient created objects to be inaccessible to the bucket owner
- (users) headers are uploaded using the correct owner when uploading to a shared bucket
- implicit project no longer causes share recipient created objects to be inaccessible to the bucket owner
- headers are uploaded using the correct owner when uploading to a shared bucket
- Fix upload not starting after cancelled uploads (#1295)
- (users) header upload should no longer crash when hundreds of files are uploaded
- header upload no longer overflows the event loop due to too many headers
- Fix s3 command error logging
- Fixed stale share deletion after bucket deletion (#1291)
- Fix Vite htmlPlugin returning undefined with Vite v7
- Fix share modal loader being stuck on sharing fail (#1290)
- Fix EC2 credential retrieval fail (#1280)
- Fix HeadBucket commands failing
- Fix hanging "gathering files" notification on Firefox on download abort
- Fix persistent loader after project-level upload (#1288)
- (users) smaller files are now correctly padded to fix incorrectly formatted tar archives
- smaller files are now correctly padded to fix incorrectly formatted tar archives
- (users) v2 buckets can now be downloaded if they contain objects, even if the size shows up as zero
- (users) v2 object downloads now work in v3 UI unless bucket names break even lax s3 naming conventions (like contain spaces for example)
- retrieve file sizes for old object downloads with `HeadObject` so the slicer uses correct length for retrieval
- don't block downloads if file size is 0, instead allow based on object count

### Removed

- Removed irrelevant sphinx docs
- Remove bulma remnants and sass dependency (#1292)
- Purge SD Submit related code (#1275)

### Added

- Added basic bucket and object deletion error toasts (#1286)
- make can now automatically pull fresh submodule branch versions
- makefile dependency checks
- Add header copy from previous implementation to bucket copy
- interruptible keyword to pipeline jobs
- (users) header addition and retrieval progress is now displayed when uploading or downloading
- Vuex store now saves the progress of header operations
- upload button is now blocked until the workers have finished loading
- dev browser files are now persisted using docker volumes

### Security

- (admins) update docker base images to something currently supported
- update docker base images to something currently supported

## [2025.12.0] - 2025-12-18

### Changed

- (users) sharing now uses S3 bucket policies, which should improve shared bucket performance
- (users) multithreaded uploads provide increased upload performance
- sharing now uses s3 bucket policies instead of Swift ACLs
- Uploads are now multithreaded and use S3 multipart uploads for larger files
- (users) Implemented stricter bucket name validation criteria (#1263)
- `/api/projects` returns additional field `title` for each project
- (users) Replaced `folder` with `bucket`, `subfolder` with `folder`
- (users) Updated API key modal text and changed to inline error validation (#1262)
- (users) Changed the text of removal button in upload modal table (#1262)
- outdated syntax in ceedling config
- aiohttp to version 3.12.15

### Removed

- much of old swift related code from backend and frontend
- (admins) deprecation warning -> `request` microservice will be removed before SD Connect v3 launch. This change will be reflected in the Helm charts in time.
- Bucket creation no longer creates segments buckets as with S3 they're not required (segments buckets are still handled in deletion as they may exist for older buckets)
- Backend API for proxying Allas Openstack Swift API
- Old backend bucket replication runner
- Swift API usage
- stdout_pretty_tests_report in ceedling config

### Added

- frontend handlers for fetching upload and header worker scripts.
- (admins) Configuration parameter for allowed CORS entry now exists
- (users) CORS entries for SD Connect implicitly upon login
- Configuration parameter for allowed CORS entry now exists
- CORS entries for SD Connect implicitly upon login
- s3 API as object storage source
- ec2 credential access
- (users) Show project title along with the number in the project selector (#1263)
- (admins) LDAP connection need five new environment variables to expose project name functionality - found in `.github/config/.env.test`
- (users) Added a placeholder footer link for cookie policy (#1262)

### Fixed

- catch exceptions on listing based bulk cors update requests, previously caused issues on fresh projects.
- (users) qa downloads now work with Firefox as well
- service worker path logic was missed in refactoring
- header issues in nginx conf
- (users) loading screen gets stuck when objects are refreshed after upload
- (users) uploads not starting correctly from the bucket listing view
- (users) downloads occasionally missing files due to an ongoing refresh
- (users) uploaded objects not being immediately viewable
- (users) downloads not starting with Firefox in SD Connect v3
- loading screen gets stuck when objects are refreshed after upload
- downloads missing files due to stale IndexedDB (by removing most of the IndexedDB)
- objects being fetched using the old API calls
- database refresh latency causing errating table rendering
- firefox downloads not accessible due to trying to load ServiceWorker from incorrect URL
- uploads started from bucket listing view now correctly check for access and create a new bucket with cors
- bucket deletion incorrectly deleting buckets from DB, where they no longer exist
- bucket creation modal doesn't implicitly add CORS info to fresh buckets
- (users) Fixed sharing permissions not being visible without scrolling (#1255)
- (users) Fixed attempting to delete subfolders only opening a confirmation modal (#1262)

### Deprecated

- Purge remaining reliance on IDB objects (#1271)

## [2025.6.0] - 2025-06-17

### Fixed

- (users) buckets owned by you no longer displayed as shared, in specific edge cases
- don't return owned bucket as part of the shared bucket listing

## [2025.4.1] - 2025-04-24

### Added

- Automated version number updating procedure

### Changed

- Updated dependencies

## [2025.4.0] - 2025-04-23

### Changed

- (users) other projects name can now be queried from the API using the `Sharing ID`
- allow fetching other projects public key if it exists in Vault
- anonymous `GET` access to id cache is now allowed

## [2025.2.0] - 2025-02-11

### Changed

- (users) (GL #1254) token modal text should be more clear now
- dependency updates
- (users) remove the need to log in twice to enforce MFA
- change end-to-end test container.cy.js

### Added

- (GL #1254) new item `tokenHint` for the token name formatting and make space for it by moving the token button a bit
- support for logging in using SDS AAI provided token for Pouta

### Fixed

- (users) (GL #1249) Bucket sizes larger than 1TB no longer show inaccurate values
- (users) Incorrect bucket size bug due to reading segment sizes

## [2024.10.2] - 2024-10-30

### Added

- make the tempurl digest algorithm configurable

### Changed

- Dependency updates
- (admins) tempurl digest algorithm can now be configured if necessary
- default to `sha1` instead of `sha256` when signing tempurls

### Removed

- Mentions of older Python versions

## [2024.10.1] - 2024-10-08

### Fixed

- (admins) ignore missing id cache for view rights
- (users) folders shared in the old UI were not visible in the new version
- ignore missing id cache for view rights

## [2024.10.0] - 2024-10-02

### Changed

- (users) (GL#1243) Container table is updated after successful share addition or deletion, not 3s after share modal closing

## [2024.8.0] - 2024-08-23

### Fixed

- (GL #1241) UI not displaying folders due to dexie v4 cache bug

### Changed

- Dependency updates

## [2024.6.1] - 2024-06-28

### Fixed

- skip adding headers if they're not defined, when downloading files without decryption
- typo in `upinit.c`

### Security

- (GL #1238) Fix insecure randomness in download session ID

## [2024.6.0] - 2024-06-07

### Fixed

- (GL #1231) Fix not being able to concurrently download multiple objects from a single container
- (GL #1234) Show after-upload object loader only in destination container

### Removed

- old eslint config file
- (GL #1233) Removed disused code enabling large downloads

### Changed

- (GL #1237) Downloaded file names no longer include subfolders
- make use of python 3.12

### Added

- (GL #947) Added download, upload, sharing end-to-end Cypress tests and updated existing ones

## [2024.04.0] - 2024-04-10

### Fixed

- (GL #1232) Fix failure to download just-uploaded files
- (GL #1229) Fix file overwrite prompt not being shown a second time
- (GL #1225) Fix upload not starting after last upload was interrupted with page refresh
- (GL #1224) Return correct shared container's items and size for test and production page

### Added

- (GL #1230) Remove temporary download files after direct download abort
- (GL #1227) Show a waiting alert when objects are being deleted
- (GL #1228) Make direct downloads cancellable
- Add configuration to reset all databases for Cypress tests

### Changed

- Display indeterminate state on download progress bar while waiting for headers

## [2024.03.0] - 2024-03-14

### Added

- (GL #1188) Simplify request proxying when downloading objects
- (GL #1221) Warn about ongoing download when switching projects

### Changed

- (GL #1188) Reduce memory pressure in download implementation by removing unnecessary object cloning
- (GL #1206) Remade UploadToast, UploadAlert, UploadNotification, UploadProgressBar, DownloadNotification into type-based Progress- components

### Fixed

- (GL #1226) Deleting a subfolder no longer results in a 404
- (GL #1188) Fix Chrome OOM issue with large downloads due to v8 gc not keeping up with the memory pressure of large requests
- (GL #1220) Fix unstable sharing permission `c-select`
- (GL #1218) Fix language not updating in sharing permission `c-select`
- (GL #1215) Fix Accessibility Page not showing when user not logging in and not rendering the translation correctly in test page

### Removed

- (GL #1208 #1217) Old download and upload session handling
- (GL #1208 #1217) Old download and upload implementation, i.e. resumable.js and backend tar archive functionality

## [2024.02.1]

### Added

- (GL #1205) Add a route back to front page from top toolbar
- (GL #1126) Added download progress bar for direct downloads (Chrome)
- (GL #1166) Added clarifying text about folder extension during download
- (GL #1168) Added notifications for failed downloads
- Update Finnish version for Accessibility statement
- (GL #1180) Add enforcing token lifetimes to signature authentication middleware

### Changed

- (GL #1197) Refactor to remove eslint supression
  - for search replaced v-html with v-if and v-for
  - for sharing and sharing tooltip including language changes
  - for share modal to comply Vue style guide
  - no-prototype-builtins and camel case
  - Cypress test related
- Refactor entries' files, IndexPage and IndexOIDCPage
- (GL #1200) New terms for sharing permissions
- (GL #1162) Change from ustar to gnu tar

### Removed

- (GL #1204) Remove old upload code from frontend

### Fixed

- (GL #1222) Fix `view destination folder` link not working with shared containers

## [2024.02.0]

### Added

- (GL #1203) Add a warning when deleting files from a shared folder
- (GL #1185) Add Accessibility page (English version)
- (GL #1174) Download files that cannot be decrypted directly as is
- (GL #1207) Make vault service id configurable via environment variable

### Changed

- (GL #1202) Change the status text of unshared folder
- Package dependency updates

### Fixed

- (GL #1187) Trim whitespace from container names before creation
- (GL #1182) Prevent folder icons in table from shrinking
- (GL #1198) Faulty subfolders in route should lead to status 404

## [2024.01.0]

### Added

- (GL #1192) Add link to privacy policy in footer

### Changed

- Package dependency updates

### Fixed

- (GL #1183) Downloaded containers having wrong sizes
- (GL #1194) Fix upload functionality after cancelling large uploads
- (GL #1196) Fix service worker stopping downloads for large containers and files
- (GL #1176) Prevent incorrect 2-step login order causing session fixation

## [2023.12.0]

### Added

- (GH #642) Add support for decrypting downloaded files
- Automate building wasm with npm
  - use `CSCfi/docker-emscripten-crypt4gh` image `1.2.0`
- Show notification when changing permission in share modal
- Use OIDC as the default Keystone login provider for SSO
- (GH #864) Vault c4ghtransit integration - Uploads object headers to Vault in addition to Object Storage
- (GH #781) Render full details of Folders you have shared and Folders shared with you
  - Show Folder status including Shared status, source project and date of sharing
  - Show tags for Folders and Objects inside them
  - Change routes from Folder view back to the equivalent Folder tab
- (GH #751) Add modal for copying folder
- (GH #746) Move container and object listings to csc-ui components
- (GH #746) Migrate buefy search to CSC styling, csc-ui component for search not an option
- (GH #714) Add modal for sharing folder with other projects
- (GH #742) Added responsive navigation
- (GH #748) Add modal for editing object's tags
- (GH #730) Add a button to copy Project Id
- (GH #674) Add modal for uploading files
- (GH #727) New upload notification
- (GH #723) Add Project information as an option under User menu
- (GH #713) Top navigation support dropdown menu, commented out old user menu items & link to browser view from app name
- (GH #645) Add menu for folder options in table view
- (GH #651) Add modal for creating folder and ability to see project members in MyCSC
- (GH #638) Added tab based folder view in browse-route
- (GH #596) Support link phrasing, icon and destination update in main navigation
- (GH #577) Updated layout for top navigation
- (GH #596) Project switcher with CSC Design system select components
- (GH #468) add support for project isolation for projects marked as restricted
  - discovery for restricted projects pending, implemented logic only for now
  - foced restricted mode can be configured on
- (GH #514) Make user roles configurable.
- (GH #546) Optional two-step login with OpenID Connect (OIDC) as the first step.
  - When OIDC is enabled, the index page is replaced with a new one, that uses CSCfi/csc-ui components.
- (GH #565) Skip second login button click when first authentication used Haka.
- (GH #599) Add support for streaming uploads allowing > 1GiB files encrypted uploads
  - Also fixes some bugs related to encrypted upload engine and repeatability
- (GH #928) Add git commit version and link to footer
- Add option to specify database port and SSL mode for request and sharing DB connections
- Add option to specify Redis Sentinel connection parameters for redis configured with Sentinel
- avoid giving over-detailed `Server` values from services
- (GH #962) Use OIDC as the default Keystone login provider for SSO
- (GH #965) Show notification when changing permission in share modal
- (GH #969) Automate building wasm with npm
- (GH #983) Make elements more semantic and improve accessibility for screen reader users
- (GH #989) Make selected Display Options consistent when browsing between pages
- (GH #944) Create new Taginput component to replace Buefy's taginput component
- (GL #944) Replace buefy upload button with a new component: `CUploadButton`
- (GL #940) Added TokenModal to replace token page
- (GL #936) Add missing icon for subfolders
- (GL #985) Add breadcrumb component
- (GL #1050) Add generic error handling for request, sharing, and upload backend components
- (GL #1051) Filter projects based on response from OIDC provider
  - introduced `SDCONNECT_ENABLED` environment variable so that we can force the check for `sdConnectProjects` claim when deployed to production
  - check `oidc_enabled` in middleware in order to invalidate session that don't contain oidc
- (GL #1043) Add folder name length validation when creating a folder, copying, uploading to a new one
- (GL #970) Cancel fetch requests when navigating away from page
- (GL #1013) Restrict users from creating folders with ending `_segments`
- (GL #923) Add `Last modified` column for Container Table
- (GL #999) Add three level sharing with view option
- (GL #947) Added cypress tests for login, adding and showing containers, uploading files
- (GL #1047) Added redis and vault monitoring to `/health` endpoint
- (GL #947) Added cypress tests for sharing folders
- (GL #987) Added keyboard navigation for all modals in the UI
- (GL #931) Added proper parallel upload and download support
  - Move tar archiving to frontend
  - Add frontend support for downloading arbitrary files as an archive
  - Use msgpack for parsing websocket data
  - Separate upload and download workers
  - Use direct file system writes if available on system
  - Move upload, download fetch calls to workers to reduce messaging overhead
- (GL #1145) Added new api for modifying write access from container's access control list
- (GL #1151) New folder moved to the top of the table for a while when created via Upload modal or Create Folder modal
- (GL #1147) Add a toast when user cannot download archive due to ustar limits on file path
- (GL #1152) Added ConfirmRouteModal to confirm navigating away from project with ongoing upload
- Add unit tests for WebAssembly C code
- (GL #1170) Added alerts to require user confirmation to change or delete sharing permissions
- Support tokens for authentication on the upload runner API
- (GL #1138) Make it possible to cancel an upload without error and a new upload can start successfully

### Changed

- (GH #779) Remove `/data` `/.segments` split in container, revert to `_segments` container for segments
- Migrate to using pyproject.toml with hatch as build tool
- Allow installing js deps with pnpm install --prod for faster and smaller install
- (GH #514) Cypress integration tests run against keystone-swift container from https://github.com/CSCfi/docker-keystone-swift.
- Improved development workflow, and added development and testing instructions.
- (GH #601) Implement new visual style using `csc-ui` in rest of the login and error pages
- (GH #601) Add a language selector to login page menu bar, using `csc-ui`
- (GH #920) Optimize docker builds, making them faster by leveraging more caching mechanisms and removing unnecessary package installation
- (GH #1009) Replace buefy toasts with c-toasts from `csc-ui`
- (GH #1014) Replace buefy snackbars with custom c-toasts from `csc-ui`
- (GL #944) Replace buefy b-input with c-text-field from `csc-ui`
- (GL #944) Replace buefy b-button with c-button from `csc-ui`
- (GL #944) Replace buefy b-select with c-select from `csc-ui`
- (GL #944) Replace buefy b-loading with c-loader from `csc-ui` and remove unused b-loading
- (GL #944) Replace buefy b-table with c-data-table from `csc-ui`
- (GH #1028) Switch from `aioredis` to `redis` library due to deprecation
- (GH #1025) add timeout to `requests` as recommended by `bandit`
- (GL #944) Replace buefy dialogs with c-modal from `csc-ui`
- (GL #944) Replace buefy notifications with c-toasts from `csc-ui`
- (GL #944) Replace buefy Autocomplete component with c-autocomplete from `csc-ui`
- (GH #982) Migrate from vue-cli to vite
- (GH #1034) Migrate to vue3
- (GL #1032) `_segments` folders no longer have tokens
- (GL #1027) Update advanced encryption options, remove private key option
- (GL #1072) Relative time (from now) made default display option for last_modified dates
- (GL #1083) Disabled `create folder` when inside containers to avoid user confusion that they can create subfolders
- (GL #1069) Forbid special characters in container names
- (GL #1074) Updated `/api/{project}` endpoint to check for `last_modified` values before returning the container list
- (GL #1105) Upload modal restricted to uploading to current container, or creating a new one in main container view
- (GL #1028) Disallow uploading files with size 0
- Use common base class for database connections
- (GL #1153) Display decimals with single digit file sizes
- (GL #1184) Move `create folder` button out of secondary nav bar into containers' view

### Fixed

- (GH #704) Fix lost folder structure in shared mode uploads
- (GH #705) Fix logic for creating folders on upload and uploading into pseudofolders
- (GH #819) Fix upload modal not pre-filling current folder name
- (GH #869) Fix pseudofolder rendering
- Fix missing footer and language-selector component setup
- Use oidc login Keystone provider for automatically forwarded SSO in oidc return
- (GH #851) Kill upload sessions upon finishing uploads to allow reuploading same files in all cases
- (GH #884) Fixed multiple bugs
  - Redirected to AllFolders view whenever the selected project changes
  - Modified function and fixed notification for removing a shared permission
  - Made modal's scroll position to be always on top when opening a modal
  - Add tooltip for Copy Share ID button
  - Fine-tuned modals' font sizes and gaps between elements
- (GH #871) Fixed for data table's folders' Options, sorting functionality, and modals' widths
- (GH #858) Fixed for multiple bugs related to modals and background page's scrolling effect
- (GH #853) Fix Node 18 needing python for npm install
- (GH #827) Fixed for updating folder's items count and size when deleting objects inside it
- (GH #788) Fixed for objects of a copied folder rendering their tags correctly
- (GH #850) Call `refreshNoUpload` on file entry in upload modal
- (GH #849) Fixed upload sometimes not starting due to lazily loaded service worker
- (GH #741) Fixed incorrect API token list logic causing an incorrect 404
- (GH #780) Fixed tables' Display Options rendering the menu options correctly when data changed
- (GH #502) Items being removed from IndexedDB on network errors.
- (GH #514) Fixed container and metadata updates.
- (GH #547) Fixed upload button being enabled when there are no files to upload.
- (GH #549) Fixed changing project keeps loading previous project data.
- (GH #550) Fixed changing project shows container from previous project.
- Correctly set the global font to Museo sans
- (GL #27) Fixed the sorting of `Shared status` table column.
- Unify editing tags modal for objects and containers
- Fix 'Share ID' tooltip formatting.
- Libupload path in docker files
- Fix hiding the pagination of data tables
- Fix shared objects functionality: visibility, deleting, editing tags
- URL does not strip the path, when that is present. Also small fixes to make it deployable under the same URL.
- (GL #933) Fix for selecting and mass deleting subfolders and files
- (GL #992) Fix for uploading folder with special chars resulted in multiple copied folders
- (GL #993) Fix for showing correct folder name when refreshing Upload view
- (GL #979) Fix for creating and uploading to a folder works at the same time
- (GL #989 #990) Fix sorting in datatable
- (GL #925) Files can be deleted when shown as paths
- (GL #965) Only files with unique paths are added for upload
- (GL #1008) Stop adding files for upload when cancel is pressed
- (GL #988) Fix for missing translation in some parts of UI
- (GL #971) Fix broken UI when session doesn't exist in the backend by setting more strict session checks in the backend
- (GL #993 #981) Fix upload not starting
- (GL #978) Fix for folder, subfolder and file's size being zero, hide segment folder from view but get it shared properly
- (GL #1010) Fix for what actions a shared folder could have with different permissions (Copy, Download & Copy, Download, Upload)
- (GL #969) Fix not validating ShareID format
- (GL #1032) Fix `_segments` folder sharing by creating a `_segments` folder when a new folder is created
- (GL #1011) Fix for preventing user from uploading to shared containers without rights
- (GL #1040) Fix for editing tags functionality for subfolder and files
- (GL #1015 #1018) Fix issues for large files upload
  - Encode comma ´,´ character in object names to avoid backend returns 500
  - Update logic for IndexedDB to handle large upload of >50 files properly
  - Add check for null session in wasm when canceling large upload of >50 files
- (GL #1034) Fix search not including shared folders or files, and search result routing
- (GL #1049) Fix for missing banner image from build version
- (GL #1044) Fix search not including subfolders into results
- (GL #1050) Fix unified token DB causing HTTP409
  - fixed `REQUEST_DB_PORT` instead of `SHARING_DB_PORT` in sharing db
  - fixed typing for python code in db so that ports are int instead of string - required for deployment
- (GL #1056) Fix creating a pseudo-container (forward slash) returning 403 and logging user out
- (GL #1050) fixed missing paths in backend: `unauth`, `forbid`, `uidown`, `badrequest`, `notfound` and front-end api responses
- (GL #1074) Fix for error when last_modified date is null/undefined
- (GL #1068) Fix copy request failing silently if container name is already in use
- (GL #1059) Fixed item deletion bug in which deleting last item on a page left open an empty page
- (GL #1081) Fix for objects' tag editings and deletion being disabled in a normal container
- (GL #1092) Fix display options' persistence for individual containers and container table
- (GL #1080 #1086) Fix subfolders changing last_modified dates when sorting and sorting by size
- (GL #1084) Disable download option for empty container and empty object
- (GL #1058) Fix shown size of copied container when source container has a lot of objects
- (GL #972) Fix for missing required param `"user"` and no match location for path `"/browse"`
- (GL #1111) Fix for Share button not always working
- (GL #1066) Fix for sharing/permissions not removed correctly
- (GL #1078) Fix overwriting existing files with upload
- (GL #1108) Fix deleting large amount of objects (~100 items) with long names
- (GL #1140) Fix Sharing permissions swapping between options after sharing
- (GL #1125) Remove shared containers if the owner container is deleted
- (GL #966) Fix upload cancel/finish breaking upload and download functions due to `ServiceWorker` issues
- (GL #1137) Fix upload repeatability and worker lifecycle issues leading to upload unavailability
- (GL #1127) Fix `ServiceWorker` issues affecting Firefox downloads
- (GL #1091) Fix subfolder download button downloading only one file
- (GL #1129) Fix shared folder uploads and downloads in the new upload implementation (follow-up)
- Fix possible prototype pollution vector in upload/download workers
- (GL #1149) Fix headers no getting copied when replicating a container
- (GL #1154) Fix session cookie not getting properly clear on invalidation
- (GL #1160) Fix large uploaded file (> 5 GiB) showing wrong size in the UI
- (GL #1165) Fix download function not working reliably in Firefox
- (GL #1173) Fix new upload regressions in congested conditions

### Removed

- (GL #944) Unused views and components
  - views
    - `swift_browser_ui_frontend/src/views/Dashboard.vue`
    - `swift_browser_ui_frontend/src/views/DirectRequest.vue`
    - `swift_browser_ui_frontend/src/views/DirectShare.vue`
    - `swift_browser_ui_frontend/src/views/ShareRequests.vue`
    - `swift_browser_ui_frontend/src/views/SharedFrom.vue`
    - `swift_browser_ui_frontend/src/views/SharedTo.vue`
- (GL #944) Buefy dependency

## [v2.0.1]

### Fixed

- Deprecate `.value` from container and object db listings
  - `dexie` or `rxjs` removed this from db returns, couldn't find a change causing
    this in either project, but this is the observed behavior
- Fix routing issues from trailing slash when adding project to container ACL.
- Fix incorrect session fetch in backend when accessing objects owned by foreign projects
- Fix routing issues when accessing shared objects

## [v2.0.0]

### Added

- (GH #493) redesign upload UI
  - let users know when keys are added by default
  - compute sha256 of key instead of showing text
- add `defaultKeyMessage` to `lang.js` (GH #494)
- IndexedDB as local in-browser cache, with dexiejs as dependency.
- Cancel Upload and Clear Files added in (GH #498)

### Changed

- **BREAKING** move to aiohttp_session with Redis as session store replacing own implementation
- **BREAKING** use own client for Openstack Swift and Keystone APIs to remove synchronous parts of codebase
- **BREAKING** update API documentation updating UI API to v2.0.0
- **BREAKING** Rename code occurrences of _bucket_ to _container_ (GH #471)
- Updated dependencies in front-end as well as node.js base image to `node:14.18.3-alpine3.15`
- Redirect to front page when the session has expired. (GH #461)
- Hide most errors from the browser's console. (GH #461)
- Updated node.js base image to `node:16.14.0-alpine3.15`
- update materialdesing icon link
- update browsers list with `npx browserslist@latest --update-db`
- add margin to top footer for clearer division between content and footer
- redesign upload view as specified in issue (GH #479)
- (GH #493) redesign upload UI

  - alignment in edit view of containers & objects
  - copy container view, sharing view and token view make it consistent with other views
  - key existence should be checked with `$te` https://kazupon.github.io/vue-i18n/api/#vue-injected-methods
  - check public key exists already before adding to the table

- Drag and drop fixes (GH #497) and (GH #498)

  - stylize drag-and-drop overlay
  - use Vue store to keep public keys
  - move drag and drop files as well as files uploaded by button to store

- **BREAKING** swift-browser-ui doesn't work in Firefox's private mode, as it doesn't offer IndexedDB.
  - There is a warning message at login, and it is not possible to login in unsupported browsers.
- Improved performance by reducing number of requests after cache has been created.
  - While the cache is being created, there might be a degradation in performance for large projects.
  - Reduced number of requests for fetching object tags
- Search box in Container View now searches across all containers and objects in the project using IndexedDB.
  - Tag matches are ordered first, then containers, and then objects. In each of these 3 categories, results are ordered based on the order the matched word appears.
  - The search is different from the filtering in objects list. Query has to match beginning of tag or beginning of words extrated from the name.
  - Renamed the search box in Object list to say "Filter" instead of "Search"
  - Adding more words to the search narrows down the results. Only the first word searches the IDB, following words search in-memory.
  - A message is shown when trying to search a large project before cache is created.
  - Matching results are highlighted.
  - Results are limited to maximum 100 containers and 100 objects.

### Fixed

- Double navigation to the UploadView (GH #473)
- (GH #476) CORS error headers fix
  - add CORS headers to error HTTP responses as well
  - handle test chunk uploaded request as `204` instead of `404` as recommended by https://github.com/23/resumable.js#handling-get-or-test-requests
  - remove forgotten console.logs
- fix issue with accessing ws on devserver (GH #493)
- fix logic for disabling/enabling button for encryption, fix removal of public keys and fix upload encryption options selector positioning (GH #494)

- Drag and drop fixes (GH #497) and (GH #498)
  - avoid redundant navigation to current location for UploadView
  - clean drag-and-drop after files were added as DataTransferItemList are kept
  - fixed uploading multiple directories

### Removed

- **BREAKING** session handling without redis as session backend
- The possibility to share containers with write-only (file drop) permissions (GH #475)
- GH (GH #493) redesign upload UI
  - removed vue-material-design-icons

[Unreleased]: https://gitlab.ci.csc.fi/sds-dev/sd-connect/swift-browser-ui/compare/2026.12.2...HEAD
[2026.12.2]: https://gitlab.ci.csc.fi/sds-dev/sd-connect/swift-browser-ui/compare/2026.12.1...2026.12.2
[2026.12.1]: https://gitlab.ci.csc.fi/sds-dev/sd-connect/swift-browser-ui/compare/2026.12.0...2026.12.1
[2026.12.0]: https://gitlab.ci.csc.fi/sds-dev/sd-connect/swift-browser-ui/compare/2026.11.0...2026.12.0
[2026.11.0]: https://gitlab.ci.csc.fi/sds-dev/sd-connect/swift-browser-ui/compare/2026.10.1...2026.11.0
[2026.10.1]: https://gitlab.ci.csc.fi/sds-dev/sd-connect/swift-browser-ui/compare/2026.10.0...2026.10.1
[2026.10.0]: https://gitlab.ci.csc.fi/sds-dev/sd-connect/swift-browser-ui/compare/2026.9.4...2026.10.0
[2026.9.4]: https://gitlab.ci.csc.fi/sds-dev/sd-connect/swift-browser-ui/compare/2026.9.3...2026.9.4
[2026.9.3]: https://gitlab.ci.csc.fi/sds-dev/sd-connect/swift-browser-ui/compare/2026.9.2...2026.9.3
[2026.9.2]: https://gitlab.ci.csc.fi/sds-dev/sd-connect/swift-browser-ui/compare/2026.9.1...2026.9.2
[2026.9.1]: https://gitlab.ci.csc.fi/sds-dev/sd-connect/swift-browser-ui/compare/2026.9.0...2026.9.1
[2026.9.0]: https://gitlab.ci.csc.fi/sds-dev/sd-connect/swift-browser-ui/compare/2026.8.3...2026.9.0
[2026.8.3]: https://gitlab.ci.csc.fi/sds-dev/sd-connect/swift-browser-ui/compare/2026.8.2...2026.8.3
[2026.8.2]: https://gitlab.ci.csc.fi/sds-dev/sd-connect/swift-browser-ui/compare/2026.8.1...2026.8.2
[2026.8.1]: https://gitlab.ci.csc.fi/sds-dev/sd-connect/swift-browser-ui/compare/2026.8.0...2026.8.1
[2026.8.0]: https://gitlab.ci.csc.fi/sds-dev/sd-connect/swift-browser-ui/compare/2026.7.0...2026.8.0
[2026.7.0]: https://gitlab.ci.csc.fi/sds-dev/sd-connect/swift-browser-ui/compare/2026.6.0...2026.7.0
[2026.6.0]: https://gitlab.ci.csc.fi/sds-dev/sd-connect/swift-browser-ui/compare/2026.5.0...2026.6.0
[2026.5.0]: https://gitlab.ci.csc.fi/sds-dev/sd-connect/swift-browser-ui/compare/2026.4.6...2026.5.0
[2026.4.6]: https://gitlab.ci.csc.fi/sds-dev/sd-connect/swift-browser-ui/compare/2026.4.5...2026.4.6
[2026.4.5]: https://gitlab.ci.csc.fi/sds-dev/sd-connect/swift-browser-ui/compare/2026.4.4...2026.4.5
[2026.4.4]: https://gitlab.ci.csc.fi/sds-dev/sd-connect/swift-browser-ui/compare/2026.4.3...2026.4.4
[2026.4.3]: https://gitlab.ci.csc.fi/sds-dev/sd-connect/swift-browser-ui/compare/2026.4.2...2026.4.3
[2026.4.2]: https://gitlab.ci.csc.fi/sds-dev/sd-connect/swift-browser-ui/compare/2026.4.1...2026.4.2
[2026.4.1]: https://gitlab.ci.csc.fi/sds-dev/sd-connect/swift-browser-ui/compare/2026.4.0...2026.4.1
[2026.4.0]: https://gitlab.ci.csc.fi/sds-dev/sd-connect/swift-browser-ui/compare/2026.3.1...2026.4.0
[2026.3.1]: https://gitlab.ci.csc.fi/sds-dev/sd-connect/swift-browser-ui/compare/2026.3.0...2026.3.1
[2026.3.0]: https://gitlab.ci.csc.fi/sds-dev/sd-connect/swift-browser-ui/compare/2025.12.0...2026.3.0
[2025.12.0]: https://gitlab.ci.csc.fi/sds-dev/sd-connect/swift-browser-ui/compare/2025.6.0...2025.12.0
[2025.6.0]: https://gitlab.ci.csc.fi/sds-dev/sd-connect/swift-browser-ui/compare/2025.4.1...2025.6.0
[2025.4.1]: https://gitlab.ci.csc.fi/sds-dev/sd-connect/swift-browser-ui/compare/2025.4.0...2025.4.1
[2025.4.0]: https://gitlab.ci.csc.fi/sds-dev/sd-connect/swift-browser-ui/compare/2025.2.0...2025.4.0
[2025.2.0]: https://gitlab.ci.csc.fi/sds-dev/sd-connect/swift-browser-ui/compare/2024.10.2...2025.2.0
[2024.10.2]: https://gitlab.ci.csc.fi/sds-dev/sd-connect/swift-browser-ui/compare/2024.10.1...2024.10.2
[2024.10.1]: https://gitlab.ci.csc.fi/sds-dev/sd-connect/swift-browser-ui/compare/2024.10.0...2024.10.1
[2024.10.0]: https://gitlab.ci.csc.fi/sds-dev/sd-connect/swift-browser-ui/compare/2024.8.0...2024.10.0
[2024.8.0]: https://gitlab.ci.csc.fi/sds-dev/sd-connect/swift-browser-ui/compare/2024.6.1...2024.8.0
[2024.6.1]: https://gitlab.ci.csc.fi/sds-dev/sd-connect/swift-browser-ui/compare/2024.6.0...2024.6.1
[2024.6.0]: https://gitlab.ci.csc.fi/sds-dev/sd-connect/swift-browser-ui/-/compare/2024.04.0...2024.6.0
[2024.04.0]: https://gitlab.ci.csc.fi/sds-dev/sd-connect/swift-browser-ui/-/compare/2024.03.0...2024.04.0
[2024.03.0]: https://gitlab.ci.csc.fi/sds-dev/sd-connect/swift-browser-ui/-/compare/2024.02.1...2024.03.0
[2024.02.1]: https://gitlab.ci.csc.fi/sds-dev/sd-connect/swift-browser-ui/-/compare/2024.02.0...2024.02.1
[2024.02.0]: https://gitlab.ci.csc.fi/sds-dev/sd-connect/swift-browser-ui/-/compare/2024.01.0...2024.02.0
[2024.01.0]: https://gitlab.ci.csc.fi/sds-dev/sd-connect/swift-browser-ui/-/compare/3.0.0...2024.01.0
[2023.12.0]: https://gitlab.ci.csc.fi/sds-dev/sd-connect/swift-browser-ui/-/compare/v2.0.0...3.0.0
