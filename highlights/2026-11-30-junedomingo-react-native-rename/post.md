Ever tried renaming a React Native app by hand? Folders, bundle IDs, iOS and Android files everywhere. There's a one-liner for that.

react-native-rename by June Domingo (@junedomingo) from Ilagan City, Isabela renames your React Native app with just one command. It's been around since 2016 and still pulls over 31,000 npm downloads a month.

- Rename the whole app with npx react-native-rename@latest "new_name"
- Set a custom bundle identifier for iOS and Android at once, or for each platform separately
- Checks your git status before it touches anything
- Actively tested on React Native 0.77 and newer

Try it on a fresh branch:

git checkout -b rename-app
npx react-native-rename@latest "Travel App" -b "com.example.travelapp"

2.8k stars · JavaScript · MIT

GitHub: https://github.com/junedomingo/react-native-rename

If it's ever saved you an afternoon, give it a star and show some love to a fellow Filipino maintainer. Issues and PRs are welcome too.

#OSSPH #OpenSource #PinoyMade #ReactNative #JavaScript
