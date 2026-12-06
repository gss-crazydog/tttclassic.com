# env_model

Displays a studio model with optional animation and no collision by default. It switches between two named sequences (on and off) when triggered, and cannot be +used by players. Trigger it from another entity instead. Its on/off state resets at the start of every round.

**Keyvalues**:

| Property | Default | Description |
| --- | --- | --- |
| **Model** (model) | - | The studio model to display. |
| **Colormap** (colormap) | 0 | Recolors the model like the deathmatch top and bottom colors: (bottom color * 256) + top color. |
| **Skin** (skin) | 0 | Which skin of the model to display. |
| **Body** (body) | 0 | Which sub-model of the model to display. |
| **Sequence when on** (m_iszSequence_On) | - | Name of the sequence to play while on. Leave blank to leave the pose unchanged. |
| **Behaviour when on** (m_iAction_On) | Freeze when sequence ends | What happens when the on sequence ends. See the values below. |
| **Sequence when off** (m_iszSequence_Off) | - | Name of the sequence to play while off. Leave blank to leave the pose unchanged. |
| **Behaviour when off** (m_iAction_Off) | Freeze when sequence ends | What happens when the off sequence ends. See the values below. |

**Behaviour when on / off** (m_iAction_On / m_iAction_Off) values:

| Value | Description |
| --- | --- |
| **0** (Freeze when sequence ends) (default) | Holds the last frame of the sequence. |
| **1** (Loop) | Loops the sequence, even if the model's sequence is not set to loop. |
| **2** (Change state when sequence ends) | Switches to the other state and plays its sequence. This lets a mapper chain two sequences without a trigger. |

**Spawnflags**:

| Value | Default | Description |
| --- | --- | --- |
| **1** (Initially Off) | Off | Starts in the off state. |
| **2** (Drop to Floor) | Off | Drops the model to the floor at spawn. |
| **4** (Solid (20x20x20 box)) | Off | Players collide with a fixed 20x20x20 box around the origin. The model still cannot be shot or damaged. For a larger collision shape, use a func_wall or clip brush. |
