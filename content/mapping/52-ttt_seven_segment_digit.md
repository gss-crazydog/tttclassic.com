# ttt_seven_segment_digit

A point entity that displays one decimal digit of a number by turning a set of 7 wall segments on/off in the classic seven-segment pattern. It's driven by a "Set Value" (USE_SET) input, e.g. from a **ttt_phase_timer**.

Targetnames in this SDK aren't required to be unique. Triggering a name fires every entity that has it. To build a multi-digit display, place one **ttt_seven_segment_digit** per digit position, give them all the same targetname, and point a single **ttt_phase_timer** at that shared name. Each instance receives the same number and picks out its own digit using Divisor, Modulus, and Place.

| Property | Default | Description |
| --- | --- | --- |
| **Place** (place) | 0 | Which decimal digit of the value (after Divisor/Modulus below) this instance displays: 0 for the ones digit, 1 for the tens digit, 2 for the hundreds digit, and so on. |
| **Divisor** (divisor) | 1 | The incoming value is divided by this (integer division) before Modulus and Place are applied. Use this to convert a raw seconds count into a coarser unit. For example, use 60 on the minutes digits of a MM:SS display, so a value of 300 becomes 5 (minutes) before its digits are extracted. Leave at 1 (default) to use the value as-is. |
| **Modulus** (modulus) | 0 | If greater than 0, the value (after Divisor) is wrapped with a modulo by this before Place is applied. Use this on the digits that should reset every N units. For example, use 60 on the seconds digits of a MM:SS display, so a value of 300 becomes 0 (0 seconds past the last whole minute) instead of showing the raw seconds count. Leave at 0 (default) to disable. |
| **Segment Base Name** (segments) | - | Base name for this digit's 7 segment entities (e.g. func_wall_toggle). The 7 segments must be named *<base>_a* through *<base>_g*. For example, a base of "digit0" expects entities named digit0_a, digit0_b, digit0_c, digit0_d, digit0_e, digit0_f, and digit0_g, for the top, top right, bottom right, bottom, bottom left, top left, and middle segments respectively. |

Each segment is set explicitly on or off every time this entity receives a value (not toggled), so the display always matches the digit regardless of what it previously showed. Build each segment out of a **func_wall_toggle** shaped like that segment's bar; **ttt_seven_segment_digit** doesn't render anything itself.

Divisor and Modulus exist because this entity always receives the raw value from its Set Value input (e.g. a plain seconds count from **ttt_phase_timer**). It has no idea on its own that a mapper wants that number reformatted as minutes and seconds. Divisor converts the raw value into the unit this digit belongs to (seconds, minutes, hours, ...), and Modulus wraps that unit back down to a single 2-digit range before Place picks out its ones or tens digit. Leaving both at their defaults (Divisor 1, Modulus 0) just shows the raw value's own decimal digits, which is what you want for a plain (non-clock) countdown display.

**Example A: MM:SS Round Timer.** To build a MM:SS "time remaining" display for the active round (e.g. 300 seconds shown as "5:00"), wire up four **ttt_seven_segment_digit** entities, all sharing the same targetname (e.g. **round_timer_display**):

| Digit | Place | Divisor | Modulus | Segment Base Name |
| --- | --- | --- | --- | --- |
| Minutes (tens) | 1 | 60 | 0 | min_tens |
| Minutes (ones) | 0 | 60 | 0 | min_ones |
| Seconds (tens) | 1 | 1 | 60 | sec_tens |
| Seconds (ones) | 0 | 1 | 60 | sec_ones |

1. Build 28 segment brushes (7 per digit x 4 digits) as **func_wall_toggle** entities, named to match the Segment Base Name column above (e.g. min_tens_a through min_tens_g).
2. Create the four **ttt_seven_segment_digit** entities from the table above, all sharing the same targetname, e.g. **round_timer_display**.
3. Create a **ttt_phase_timer**, set its target to **round_timer_display**, its phase to Active Round, and check Auto Fire.

**Example B: Simple Counter.** Not every display needs the MM:SS conversion. Leaving Divisor at its default of 1 and Modulus at its default of 0 just shows a value's own raw decimal digits. This builds a plain 2-digit countdown that shows the raw seconds-remaining value directly (e.g. counting down "45", "44", "43", ... to "00"):

| Digit | Place | Divisor | Modulus | Segment Base Name |
| --- | --- | --- | --- | --- |
| Tens | 1 | 1 | 0 | count_tens |
| Ones | 0 | 1 | 0 | count_ones |

1. Build 14 segment brushes (7 per digit x 2 digits) as **func_wall_toggle** entities, named to match the Segment Base Name column above.
2. Create the two **ttt_seven_segment_digit** entities from the table above, both sharing the same targetname, e.g. **simple_counter_display**.
3. Create a **ttt_phase_timer**, set its target to **simple_counter_display**, its phase to Active Round, and check Auto Fire.

The same pattern works for any other raw number, not just a phase timer's seconds. Point anything that fires a Set Value with a number (e.g. a **game_counter_set**) at the shared targetname instead.
