#!/usr/bin/env bash
set -euo pipefail

fail() { echo "$*" >&2; exit 1; }

command -v adb >/dev/null || fail "Install Android SDK Platform Tools and put adb on PATH."
adb version
devices=$(adb devices -l)
printf '%s\n' "$devices"
serial=${ANDROID_SERIAL:-}
[[ -n "$serial" ]] || fail "Set ANDROID_SERIAL to the Poco's USB serial shown by adb devices -l."
entry=$(awk -v wanted="$serial" '$1 == wanted {print}' <<< "$devices")
[[ -n "$entry" ]] || fail "The selected serial is absent. Connect the Poco by USB."
read -r _ state details <<< "$entry"
case "$state" in
    device) ;;
    unauthorized) fail "Unlock the Poco, accept the USB debugging prompt and retry." ;;
    *) fail "Selected device state: $state. Check the cable and USB permissions." ;;
esac

# Some adb backends omit the usb: field. -d selects a single hardware USB transport.
if [[ " $details " != *" usb:"* ]]; then
    usb_serial=$(adb -d get-serialno) || fail "Unable to identify a unique USB transport. Disconnect other USB devices and retry."
    [[ "$usb_serial" == "$serial" ]] || fail "The selected serial does not match the USB device."
fi
apk=${APK:-}
[[ "$apk" == *.apk && -s "$apk" && -f "$apk" ]] || fail "Set APK to the exported debug .apk file."
# Resolve relative paths so adb always receives an unambiguous file argument.
[[ "$apk" == /* ]] || apk="$PWD/$apk"
adb -s "$serial" install -r "$apk"
echo "Open the game on the Poco and record the checks in verify/android-playtest.md."
