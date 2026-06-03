import subprocess
import psutil
import os
import webbrowser

def check_adb_installation():
    try:
        # Attempt to run the ADB command
        subprocess.run("adb version", stdout=subprocess.PIPE, stderr=subprocess.PIPE, shell=True, check=True)
        return True
    except subprocess.CalledProcessError:
        return False

def is_process_running(process_name):
    for process in psutil.process_iter(attrs=['name']):
        if process.info['name'] == process_name:
            return True
    return False

def install_apk_on_emulator():
    apk_name = input("Enter the name of the test APK (case-sensitive): ")
    apk_path = f"C:\\Users\\Olani\\Downloads\\{apk_name}"  # Adjust the path as needed

    try:
        # Install the APK on the emulator using ADB
        subprocess.run(f"adb install {apk_path}", shell=True, check=True)
        print(f"{apk_name} installed successfully on the emulator.")
    except subprocess.CalledProcessError as e:
        print(f"Error: {e}")
        print(f"Failed to install {apk_name} on the emulator.")

def check_apktool_installation():
    try:
        # Attempt to run the APKTool command
        subprocess.run("apktool", stdout=subprocess.PIPE, stderr=subprocess.PIPE, shell=True, check=True)
        return True
    except subprocess.CalledProcessError:
        return False

def decompile_apk():
    apk_name = input("Enter the name of the test APK to decompile (case-sensitive): ")
    apk_path = f"C:\\Users\\Olani\\Downloads\\{apk_name}"  # Adjust the path as needed

    if check_apktool_installation():
        try:
            # Use APKTool to decompile the APK
            subprocess.run(f"apktool d {apk_path}", shell=True, check=True)
            decompiled_folder = f"{apk_name.replace('.apk', '')}"  # Remove .apk extension
            print(f"{apk_name} decompiled successfully. The decompiled files are located in: {decompiled_folder}")
        except subprocess.CalledProcessError as e:
            print(f"Error: {e}")
            print(f"Failed to decompile {apk_name}.")
    else:
        print("APKTool is not installed. Please install it to decompile APKs.")

def run_JADX_tool(apk_path):
    jadx_name = input("Enter the name of the JADX tool executable (case-sensitive): ")
    jadx_path = f"C:\\Users\\Olani\\Downloads\\{jadx_name}"  # Adjust the path as needed

    if os.path.exists(jadx_path):
        try:
            # Run the JADX tool with the specified APK
            subprocess.run([jadx_path, apk_path], shell=True, check=True)
            print(f"{jadx_name} opened successfully with the APK.")
        except subprocess.CalledProcessError as e:
            print(f"Error: {e}")
            print(f"Failed to run {jadx_name} with the APK.")
    else:
        print(f"{jadx_name} not found in the Downloads directory. Please provide the correct tool name.")

def check_docker_installation():
    try:
        # Attempt to run the Docker version command
        subprocess.run("docker --version", stdout=subprocess.PIPE, stderr=subprocess.PIPE, shell=True, check=True)
        return True
    except subprocess.CalledProcessError:
        return False

def check_mobsf_docker_image():
    try:
        # Check if the MobSF Docker image is available locally
        subprocess.run("docker image inspect opensecurity/mobile-security-framework-mobsf:latest", shell=True, check=True)
        return True
    except subprocess.CalledProcessError:
        return False

def pull_mobsf_docker_image():
    if not check_mobsf_docker_image():
        try:
            # Pull the MobSF Docker image if it's not available locally
            subprocess.run("docker pull opensecurity/mobile-security-framework-mobsf", shell=True, check=True)
            print("MobSF Docker image pulled successfully.")
        except subprocess.CalledProcessError as e:
            print(f"Error: {e}")
            print("Failed to pull the MobSF Docker image.")
    else:
        print("MobSF Docker image is already available locally.")

def run_mobsf_docker_container():
    try:
        # Run MobSF in a Docker container
        subprocess.run("docker run -it --rm -p 8000:8000 opensecurity/mobile-security-framework-mobsf:latest", shell=True, check=True)
        print("MobSF Docker container started successfully.")
    except subprocess.CalledProcessError as e:
        print(f"Error: {e}")
        print("Failed to start MobSF Docker container.")

def open_mobsf_web_interface():
    # Open MobSF web interface in a web browser
    webbrowser.open("http://localhost:8000")
    print("MobSF web interface is running at http://localhost:8000.")
    print("Upload the APK for static analysis.")
    print("For dynamic analysis, refer to https://mobsf.github.io/docs/#/dynamic_analyzer?id=android-studio-emulator for instructions.")

def capture_network_traffic():
    tcpdump_name = input("Enter the name of the tcpdump executable (case-sensitive): ")
    tcpdump_path = f"C:\\Users\\Olani\\Downloads\\{tcpdump_name}"  # Adjust the path as needed

    try:
        # Push tcpdump to the emulator
        subprocess.run(f"adb push {tcpdump_path} /data/local/tmp/{tcpdump_name}", shell=True, check=True)
        print(f"{tcpdump_name} pushed to emulator successfully.")
        
        # Grant execute access to the tcpdump file
        subprocess.run(f"adb shell chmod +x /data/local/tmp/{tcpdump_name}", shell=True, check=True)
        print(f"Write access granted to {tcpdump_name} on emulator.")
        
        # Capture network traffic
        subprocess.run(f"adb shell /data/local/tmp/{tcpdump_name} -v -s 0 -w /sdcard/capture.pcap", shell=True, check=True)
        print("Capturing network traffic. Please run the target app and browse as needed.")
        
        input("Press Enter to stop capturing...")

        # Pull the capture.pcap file to the Windows machine
        subprocess.run("adb pull /sdcard/capture.pcap C:\\Users\\Olani\\Downloads\\capture.pcap", shell=True, check=True) # Adjust the path as needed
        print("Network traffic capture completed. capture.pcap file saved to Downloads directory.")
    except subprocess.CalledProcessError as e:
        print(f"Error: {e}")
        print(f"Failed to capture network traffic with {tcpdump_name} on the emulator.")

def check_wireshark_installation():
    try:
        # Attempt to run the Wireshark command
        subprocess.run("wireshark --version", stdout=subprocess.PIPE, stderr=subprocess.PIPE, shell=True, check=True)
        return True
    except subprocess.CalledProcessError:
        return False

def open_capture_with_wireshark():
    capture_path = "C:\\Users\\Olani\\Downloads\\capture.pcap"  # Adjust the path as needed

    if os.path.exists(capture_path):
        try:
            # Start Wireshark and open the capture file
            subprocess.Popen(["wireshark", capture_path])
            print(f"Wireshark started. Opening {capture_path}...")
        except subprocess.CalledProcessError as e:
            print(f"Error: {e}")
            print("Failed to start Wireshark or open the capture file.")
    else:
        print("Capture file not found. Please provide the correct file path.")

def check_burp_suite_installation():
    try:
        # Attempt to run the Burp Suite command
        subprocess.run("burpsuite --version", stdout=subprocess.PIPE, stderr=subprocess.PIPE, shell=True, check=True)
        return True
    except subprocess.CalledProcessError:
        return False

def start_burp_suite():
    if check_burp_suite_installation():
        print("Burp Suite is installed.")
        print("Visit 'https://portswigger.net/burp/documentation/desktop/tools/intruder/uses/fuzzing' for Burp Suite instructions.")
    else:
        print("Burp Suite is not installed. Please install it to continue.")

if __name__ == "__main__":
    # Define the process names for Android Studio and the emulator
    android_studio_process_name = "studio64.exe"  # Adjust this as needed
    emulator_process_name = "emulator.exe"  # Adjust this as needed

    # Check if Android Studio is running
    if is_process_running(android_studio_process_name):
        print("Android Studio is running.")
    else:
        print("Android Studio is not running. Please start Android Studio.")

    # Check if an emulator is running
    if is_process_running(emulator_process_name):
        print("An emulator is running.")
        install_apk_on_emulator()
    else:
        print("No emulator is running. Please start an emulator.")

    # Check ADB installation
    if check_adb_installation():
        print("ADB is installed and available.")
    else:
        print("ADB is not installed. Please install it to continue.")

    # Check if APKTool is installed and decompile APK
    decompile_apk()
    
    # Check if JADX tool is installed and run it
    apk_path = input("Enter the path of the APK to open with JADX (e.g., C:\\path\\to\\app.apk): ")
    run_JADX_tool(apk_path)

    # Check if Docker is installed
    if check_docker_installation():
        print("Docker is installed.")
        # Check if MobSF Docker image is pulled, and pull if not
        pull_mobsf_docker_image()
        # Run MobSF Docker container in the background
        mobsf_container_process = subprocess.Popen(
            "docker run -d -p 8000:8000 opensecurity/mobile-security-framework-mobsf:latest",
            shell=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        print("MobSF Docker container started successfully in the background.")
        # Open MobSF web interface
        open_mobsf_web_interface()
    else:
        print("Docker is not installed. Please install Docker to continue with MobSF.")

    # Capture network traffic with tcpdump
    capture_network_traffic()

    # Check if Wireshark is installed and open the capture file
    if check_wireshark_installation():
        open_capture_with_wireshark()
    else:
        print("Wireshark is not installed. Please install it to analyze network traffic.")
    
    # Check if Burp Suite is installed and provide instructions
    start_burp_suite()
