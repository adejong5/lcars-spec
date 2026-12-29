# Interaction

What happens when someone uses a screen. How a control looks in each state is in
[Components](components/README.md#states).

### N1. A press is answered in two steps

A control must show the press at once ([M9](motion.md#m9-a-press-shows-at-once)), and must show its
new state when the system reports it ([B2](components/README.md#reported-state)). If the system does
not answer within a few seconds, the control returns to its old state and says that it failed.

- **Why:** the first step says *heard*, and the second says *done*. They are not the same.
- **From:** Web for the first. Duotronic and LCARdS for the second. What happens on a failure is this
  specification's own.
- **Standing:** Proposed.

### N2. A dangerous action asks first

An action that is hard to undo, or that affects safety, must ask before it runs. The question names
the action, and the button that confirms it says what will happen, such as OPEN GARAGE rather than
YES. The button that cancels is as easy to find.

- **Why:** a wall screen gets touched by sleeves, children and cats.
- **From:** LCARdS for the question. The words on the buttons are this specification's own.
- **Standing:** Proposed.

Turning on a light needs no question. A question before every press teaches people to answer
without reading.

### N3. Every screen can be reached from every other

Moving between screens should take one press, from the same place on every screen
([Y2](layouts/README.md#the-frame-stays)). The block of the current screen takes the accent.

- **Why:** a console is used standing up, and in passing. Nobody should have to go back to a start
  screen.
- **From:** Duotronic, ESP32 and Web, whose sidebars hold the navigation.
- **Standing:** Proposed.

### N4. A large set is split by the job of the console

If a set has more screens than its sidebar can name, it should be split into sets for different
consoles, each with the screens that its own readers need.

- **Why:** a hallway screen and an engineer's console answer different questions.
- **From:** Duotronic.
- **Standing:** Proposed.

### N5. A slider follows the finger, and acts when let go

The fill and the number should follow the finger while it moves. The new value should be sent when
the finger lifts, or a few times a second if the effect can be seen, such as the brightness of a
lamp.

- **Why:** a hundred commands for one movement can leave a device far behind the hand.
- **From:** This specification.
- **Standing:** Proposed.

### N6. Nothing depends on hover, a hold or a double press alone

A control may have more actions on a long or a double press, but its main action must be a single
press. Anything found only by holding or by hovering must also be reachable another way.

- **Why:** a touch screen has no hover, and nothing on the screen shows that a hold will work.
- **From:** LCARdS for the extra actions. The limit is this specification's own.
- **Standing:** Proposed.
