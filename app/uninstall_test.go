package main

import (
	"strings"
	"testing"
)

func TestUninstallKeyNameIsStablePerInstall(t *testing.T) {
	def := `C:\Users\me\AppData\Local\TrySigmaOS`
	if got := uninstallKeyName(def, def); got != "TrySigmaOS" {
		t.Fatalf("default install key: %q", got)
	}
	a := uninstallKeyName(`E:\SigmaOS\TrySigmaOS`, def)
	b := uninstallKeyName(`e:\sigmaos\trysigmaos\`, def)
	if a != b || !strings.HasPrefix(a, "TrySigmaOS-") || len(a) != len("TrySigmaOS-")+8 {
		t.Fatalf("alternate install keys differ or are malformed: %q %q", a, b)
	}
	if uninstallKeyName(`D:\Other`, def) == a {
		t.Fatal("different folders must not share a key")
	}
	if got := uninstallDisplayName(`E:\SigmaOS\TrySigmaOS`, def); got != `Try SigmaOS (E:\SigmaOS\TrySigmaOS)` {
		t.Fatalf("display name: %q", got)
	}
}

func TestUninstallCommandQuotesPaths(t *testing.T) {
	got := uninstallCommand(`E:\My SigmaOS\TrySigmaOS.exe`, `E:\My SigmaOS`)
	if got != `"E:\My SigmaOS\TrySigmaOS.exe" -dir "E:\My SigmaOS" -uninstall` {
		t.Fatalf("command: %s", got)
	}
	if displayVersion("v0.0.12-preview") != "0.0.12-preview" {
		t.Fatal("display version keeps the v prefix")
	}
}
