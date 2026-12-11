const preset = require('@react-native/jest-preset/jest-preset');

module.exports = {
  preset: '@react-native/jest-preset',
  transform: {
    ...preset.transform,
    '^.+\\.(js|jsx|ts|tsx)$': require.resolve('babel-jest'),
  },
  moduleNameMapper: {
    ...preset.moduleNameMapper,
    '\\.css$': '<rootDir>/__mocks__/styleMock.js',
  },
  transformIgnorePatterns: preset.transformIgnorePatterns.map((pattern) =>
    pattern.replace(
      'node_modules/(?!',
      'node_modules/(?!(react-native-css-interop|nativewind)/|',
    ),
  ),
};
