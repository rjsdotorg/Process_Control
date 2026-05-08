import logging
import psutil
from datetime import datetime

"""
logging.basicConfig(
    filename='report.log',       # Log file name
    level=logging.INFO,           # Logging level: DEBUG, INFO, WARNING, ERROR, CRITICAL
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)
"""

WHITELIST = [
    # Base system
    "System", "System Idle Process", "Registry", "MemCompression", "msedgewebview2.exe",
    "smss.exe", "csrss.exe", "wininit.exe", "services.exe", "lsass.exe",
    "svchost.exe", "fontdrvhost.exe", "dwm.exe",

    # Graphical interface and shell
    "explorer.exe", "SearchApp.exe", "SearchIndexer.exe", "StartMenuExperienceHost.exe",
    "ShellExperienceHost.exe", "RuntimeBroker.exe", "sihost.exe", "ctfmon.exe",

    # Consoles and native tools
    "cmd.exe", "cmd64.exe", "conhost.exe", "powershell.exe", "powershell_ise.exe",
    "taskmgr.exe", "netstat.exe", "notepad.exe", "taskhostw.exe", "taskeng.exe",

    # Visual Studio Code and support processes
    "Code.exe", "CodeHelper.exe", "node.exe", "electron.exe", "WindowsTerminal.exe",
    "msbuild.exe", "python.exe", "python3.exe",

    # SysInternals and other trusted utilities
    "procexp.exe", "autoruns.exe", "procmon.exe",

    # Update services, drivers, or control services
    "wuauclt.exe", "rundll32.exe", "audiodg.exe", "NisSrv.exe",
    "SecurityHealthService.exe", "SecurityHealthSystray.exe",
    "WMIPrvSE.exe", "TrustedInstaller.exe", "TiWorker.exe",

    # Graphics drivers (optional if using Intel/Nvidia)
    "igfxtray.exe", "IntelGraphicsCommandCenter.exe", "igfxCUIService.exe", "igfxEM.exe",

    # Other allowed processes (including Jade - HP specific)
    "ShellHost.exe", "AggregatorHost.exe", "WmiPrvSE.exe", "WUDFHost.exe", "LsaIso.exe",
    "unsecapp.exe", "MicUsage.exe", "RtkAudUService64.exe", "RtkAudioService64.exe",
    "NVDisplay.Container.exe", "uihost.exe", "wlanext.exe", "SearchProtocolHost.exe",
    "ipf_uf.exe", "ipfsvc.exe", "MsMpEng.exe", "MicrosoftEdgeUpdate.exe", "OfficeClickToRun.exe",
    "MpDefenderCoreService.exe", "spoolsv.exe", "KAPSService.exe", "KNDBWMService.exe",
    "KAPS.exe", "KNDBWM.exe", "AcerDIAgent.exe", "AcerCCAgent.exe", "UBTService.exe",
    "CamUsage.exe", "servicehost.exe", "ADESv2BW.exe", "Secure System",
    "RtkNGUI64.exe", "EPCP.exe", "IntelCpHDCPSvc.exe", "LockApp.exe", "esif_uf.exe",
    "XtuService.exe", "IntelCpHeciSvc.exe", "LMS.exe", "jhi_service.exe", "dllhost.exe",
    "smartscreen.exe", "PresentationFontCache.exe", "AppVShNotify.exe", "UserOOBEBroker.exe",
    "CompPkgSrv.exe", "EEventManager.exe", "ETDTouch.exe", "SystemSettingsBroker.exe",
    "ApplicationFrameHost.exe", "esif_assist_64.exe", "PhoneExperienceHost.exe", "ETDCtrl.exe",
    "TextInputHost.exe", "RAVBg64.exe", "aesm_service.exe", "SocketHeciServer.exe",
    "ETDCtrlHelper.exe", "Microsoft.SharePoint.exe", "logi_crashpad_handler.exe",
    "FileCoAuth.exe", "identity_helper.exe", "SearchHost.exe", "TabTip.exe",

    #Dell = Windows
    "lsass.exe", "fontdrvhost.exe", "WUDFHost.exe", "IntelCpHDCPSvc.exe", "NVDisplay.Container.exe", "wsc_proxy.exe", "Memory",
    "igfxCUIServiceN.exe", "aswToolsSvc.exe", "spoolsv.exe", "WmiPrvSE.exe", "aswEngSrv.exe", "PresentationFontCache.exe",
    "dasHost.exe", "aswidsagent.exe", "SearchIndexer.exe", "unsecapp.exe", "afwServ.exe", "AdminService.exe", "OneApp.IGCC.WinService.exe",
    "armsvc.exe", "svchost.exe", "OfficeClickToRun.exe", "esif_uf.exe", "nvcontainer.exe", "jhi_service.exe", "QcomWlanSrvx64.exe",
    "SmartByteAnalyticsService.exe", "servicehost.exe", "RtkAudUService64.exe", "SmartByteNetworkService.exe", "RstMwService.exe",
    "MpDefenderCoreService.exe", "WavesSysSvc64.exe", "WMIRegistrationService.exe", "MsMpEng.exe", "escsvc64.exe", "RAPSService.exe",
    "RAPS.exe", "conhost.exe", "AggregatorHost.exe", "SecurityHealthService.exe", "Dell.D3.WinSvc.exe", "DellSupportAssistRemedati.exe",
    "ServiceShell.exe", "csrss.exe", "winlogon.exe", "dwm.exe", "uihost.exe", "sihost.exe", "igfxEMN.exe", "taskhostw.exe", "ShellHost.exe",
    "explorer.exe", "SearchHost.exe", "StartMenuExperienceHost.exe", "RuntimeBroker.exe", "Widgets.exe", "WidgetService.exe",
    "smartscreen.exe", "ctfmon.exe", "SecurityHealthSystray.exe", "ShellExperienceHost.exe", "SearchFilterHost.exe",
    "SearchProtocolHost.exe", "dllhost.exe", "ApplicationFrameHost.exe", "audiodg.exe", "WindowsPackageManagerServ.exe", "VSSVC.exe",
    "SrTasks.exe", "msiexec.exe", "UserOOBEBroker.exe", "Code.exe", "pet.exe", "cmd.exe", "tasklist.exe", "AvastUI.exe",

    #Lenovo = Windows
    "ETDService.exe", "spoolsv.exe", "OfficeClickToRun.exe", "MpDefenderCoreService.exe", "MsMpEng.exe", "RtkAudUService64.exe", "DAX3API.exe", "FMService64.exe", "RtkBtManServ.exe",
    "dasHost.exe", "DAX3API.exe", "audiodg.exe",  "dllhost.exe", "ETDCtrlHelper.exe", "ETDCtrl.exe",  "sihost.exe", "taskhostw.exe", "explorer.exe",  "ETDTouch.exe",  "SearchIndexer.exe",
    "StartMenuExperienceHost.exe", "RuntimeBroker.exe", "SearchApp.exe", "ctfmon.exe", "NisSrv.exe", "TextInputHost.exe", "SecurityHealthSystray.exe",
    "SecurityHealthService.exe", "RtkAudUService64.exe", "taskhostw.exe", "conhost.exe", "cmd.exe",  "ApplicationFrameHost.exe", "UserOOBEBroker.exe",  "SgrmBroker.exe", "CompPkgSrv.exe",
    "WmiPrvSE.exe", "SearchProtocolHost.exe","OfficeClickToRun.exe", "HxOutlook.exe", "HxTsr.exe", "HxAccounts.exe", "MicrosoftEdgeUpdate.exe", "tasklist.exe",
    "ShellExperienceHost.exe", "SystemSettings.exe", "backgroundTaskHost.exe",

    # misc allowed processes (including browsers, utilities, and common apps)
    "brave.exe", "SynTPHelper.exe", "ibtsiva.exe", "ibmpmsvc.exe", "SynTPEnhService.exe", "PowerMgr.exe", "GitHubDesktop.exe", "MBAMService.exe", "SynTPEnh.exe", "SynLenovoHelper.exe",
    "SynTPLpr.exe", "Taskmgr.exe", "igfxHK.exe", "igfxTray.exe", "RAVCpl64.exe", "LSB.exe", "CCleaner_service.exe", "MoUsoCoreWorker.exe", "Eraser.exe", "Malwarebytes.exe",
    "notepad++.exe", "backgroundTaskHost.exe", "git.exe", "GitHubDesktop.exe",
    "git-remote-https.exe", "git-credential-desktop.exe", "git-credential-manager.exe", "sh.exe", "AppHostRegistrationVerifier.exe", "LSBUpdater.exe", "git-lfs.exe", "Update.exe",
    "AgentRansack.exe", "Update.exe",
]


WHITELIST_PID = [0, 4, 428]

def show_windows_processes(whitelist, whitelist_pid):
    in_white = []
    not_in_white = []

    for proc in psutil.process_iter(['pid', 'name', 'username']):
        try:
            name = proc.info['name']
            pid = proc.info['pid']
            print(f"PID: {pid}, Name: {repr(name)}")

            if pid in whitelist_pid or (name and name in whitelist):
                in_white.append(pid)
                print(f"Authorized process '{name}', '{pid}' is in whitelist")
            else:
                not_in_white.append(pid)
                print(f"Unauthorized process '{name}', '{pid}' is NOT in whitelist")
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    return in_white, not_in_white



def end_process_windows(not_white):
    blocked_processes = []

    for pid in not_white:
        try:
            p = psutil.Process(pid)
            user = p.username()
            process_name = p.name()

            p.terminate()
            p.wait(timeout=5)

            # If it terminates correctly, add it to the report list.
            blocked_processes.append({
                "name": process_name,
                "pid": pid,
                "user": user,
                "time": datetime.now().strftime("%H:%M:%S"),
                "reason": "Process not in whitelist"
            })

            write_log(f"Blocked process: {process_name} (PID: {pid}), User: {user}", "info")

        except psutil.TimeoutExpired:
            try:
                p.terminate()
            except:
                pass
        except (psutil.NoSuchProcess, psutil.AccessDenied, PermissionError) as e:
            print(f"Could not terminate process {pid}: {e}\n")

    return blocked_processes

def write_log(message, level="info"):
    if level == "info":
        logging.info(message)
    elif level == "warning":
        logging.warning(message)
    elif level == "error":
        logging.error(message)
    elif level == "debug":
        logging.debug(message)
    elif level == "critical":
        logging.critical(message)
    else:
        logging.info(message)


def main_windows():
    in_white, not_white = show_windows_processes(WHITELIST, WHITELIST_PID)
    print(f'Authorized Process = {len(in_white)}')
    print(f"Unauthorized Process = {len(not_white)}")
    blocked = end_process_windows(not_white)
    return blocked


