# react-native-rename

## Basics
- Repo: https://github.com/junedomingo/react-native-rename
- Description: Rename react-native app with just one command
- Stars: 2,772 · Forks: 266 (as of 2026-11-30)
- Language: JavaScript · License: MIT
- Topics: cli, react-native, react-native-rename, rename
- Created: 2016-09-20 · Last push: 2026-08-04 · Archived: no
- Latest release: v3.3.2 (2026-05-31)
- npm: https://www.npmjs.com/package/react-native-rename
- npm downloads: 31,029 in the last month (2026-10-30 to 2026-11-28)
- Homepage: none
- filipino_made: yes (listed in awesome-pinoy-made; owner location: Ilagan City, Isabela, Philippines)

## What it does
Renames a React Native app with a single command. Assumes the project was created with
`react-native init` or the Expo bare workflow.

## Who made it
June Domingo (@junedomingo), Ilagan City, Isabela, Philippines.
Top contributors: junedomingo, vomchik, ajcrites, dopplerDistortion.

## Notable features
- One command: `npx react-native-rename@latest "new_name"`
- Optional custom bundle identifier for iOS and Android (`-b`), or separately (`--iosBundleID`, `--androidBundleID`)
- `-p` / `--pathContentStr` to replace folders, files, and their content using a custom string
- Checks git status before renaming (skip with `--skipGitStatusCheck`)
- Actively tested on React Native 0.77+ (0.77.1, 0.81.6, 0.85.3); requires Node.js 20.19.0+

## Caveats (from README)
Doesn't rename build artifacts such as `ios/build` or CocoaPods targets. Clean, rebuild, and reinstall dependencies after renaming.

## How to try it
```
git checkout -b rename-app
npx react-native-rename@latest "Travel App" -b "com.example.travelapp"
```

## Sources
- gh api repos/junedomingo/react-native-rename (+ /readme, /contributors, /releases/latest)
- gh api users/junedomingo
- https://api.npmjs.org/downloads/point/last-month/react-native-rename
- ../awesome-pinoy-made/data.json
