import { describe, expect, it } from 'vitest';
import { DEFAULT_WAKE_WORD, stripWakeWord, wakeWordRegex } from './wakeWord';

describe('wake word', () => {
  it('defaults to Friday', () => {
    expect(DEFAULT_WAKE_WORD).toBe('Friday');
    expect(wakeWordRegex().test('Hey Friday, what time is it')).toBe(true);
  });

  it('accepts common mishearings of the default word', () => {
    for (const heard of ['fry day what is up', 'okay fri day', 'Fridays']) {
      expect(wakeWordRegex('Friday').test(heard)).toBe(true);
    }
  });

  it('does not fire on look-alike words', () => {
    expect(wakeWordRegex().test('open the fridge')).toBe(false);
  });

  it('supports a custom word and escapes regex characters', () => {
    expect(wakeWordRegex('computer').test('Computer, lights on')).toBe(true);
    expect(wakeWordRegex('a.b').test('axb')).toBe(false);
    expect(wakeWordRegex('hey buddy').test('hey   buddy do this')).toBe(true);
  });

  it('removes the wake word from the question', () => {
    expect(stripWakeWord('Hey Friday, what time is it?')).toBe('what time is it?');
    expect(stripWakeWord('what time is it?', 'Friday')).toBe('what time is it?');
  });
});
