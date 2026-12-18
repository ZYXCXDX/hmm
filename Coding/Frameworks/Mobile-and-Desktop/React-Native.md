---
id: coding.frameworks.mobile-and-desktop.react-native
title: "React-Native"
type: reference
domain: Coding
related:
  - Coding/Frameworks/Frontend-Web/React.md
---

# React Native

## Kapan dipakai
Aplikasi iOS/Android native dengan React. Tim resmi menyarankan framework seperti Expo untuk project baru.

## Sintaks inti
```tsx
import { FlatList, Pressable, StyleSheet, Text } from "react-native";
import { SafeAreaView } from "react-native-safe-area-context";

export default function Screen({ items }: { items: Item[] }) {
  return (
    <SafeAreaView style={styles.screen}>
      <FlatList
        data={items}
        keyExtractor={(i) => i.id}
        renderItem={({ item }) => (
          <Pressable accessibilityRole="button" onPress={() => open(item)}>
            <Text style={styles.row}>{item.title}</Text>
          </Pressable>
        )}
      />
    </SafeAreaView>
  );
}

const styles = StyleSheet.create({
  screen: { flex: 1 },
  row: { padding: 16, fontSize: 16 },
});
```

## Idiom
- Flexbox (default arah `column`); teks selalu di dalam `Text`.
- Navigasi: Expo Router atau React Navigation.
- File per platform: `.ios.tsx` / `.android.tsx`.

## Catatan versi
- New Architecture kini satu-satunya; API Legacy Architecture terus dihapus. Cek kompatibilitas library.
- `SafeAreaView` bawaan deprecated; pakai `react-native-safe-area-context`.
- `TextInput` `blurOnSubmit` sudah dihapus; pakai `submitBehavior`.

## Pitfalls
- `ScrollView` untuk list panjang.
- Menyimpan token di AsyncStorage; pakai secure storage.
- Animasi di JS thread; pakai Reanimated.
- Hanya menguji di simulator.

## Tooling dan testing
- `npx create-expo-app`, EAS Build/Update, React Native DevTools.
- Jest + React Native Testing Library; E2E: Maestro atau Detox.
