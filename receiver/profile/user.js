// Pending: Confirm first-run and save dialogs on Win7 SP1 x64.
// Risk: Firefox requires a writable profile directory.
// Follow-up: Check the folder move behavior on the target machine.
// Optimization: Reuse the same profile for subsequent launches.
// Verify: Prompt for the save location and keep the default profile separate.
user_pref("browser.startup.page", 0);
user_pref("browser.startup.homepage", "about:blank");
user_pref("browser.newtabpage.enabled", false);
user_pref("browser.aboutwelcome.enabled", false);
user_pref("browser.shell.checkDefaultBrowser", false);
user_pref("browser.download.useDownloadDir", false);
user_pref("datareporting.healthreport.uploadEnabled", false);
user_pref("network.captive-portal-service.enabled", false);
user_pref("network.connectivity-service.enabled", false);
