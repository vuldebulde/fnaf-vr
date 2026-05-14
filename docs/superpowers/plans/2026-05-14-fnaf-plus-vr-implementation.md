# FNAF Plus VR Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a complete VR conversion of FNAF Plus for PC VR using Unreal Engine 5 Blueprints.

**Architecture:** Seated VR experience where player sits in security office, uses motion controllers to interact with doors, lights, and security tablet. Animatronics have individual AI behaviors. Multiple difficulty modes including Nightmare and IMPOSSIBLE NIGHT.

**Tech Stack:** Unreal Engine 5, Blueprints (no C++), OpenXR, FModel for asset extraction

---

## File Structure

```
FNAFPlusVR/
├── Content/
│   ├── Maps/
│   │   └── SecurityOffice.umap          # Main game level
│   ├── Blueprints/
│   │   ├── Core/
│   │   │   ├── BP_GameMode.uasset       # Game state, night progression
│   │   │   ├── BP_GameState.uasset      # Persistent data (unlocks, attempts)
│   │   │   └── BP_NightManager.uasset   # Time, win/lose conditions
│   │   ├── Player/
│   │   │   ├── BP_VRPlayer.uasset       # VR pawn with camera
│   │   │   ├── BP_VRHand.uasset         # Hand with interaction
│   │   │   └── BP_GrabComponent.uasset  # Grab/interact logic
│   │   ├── Office/
│   │   │   ├── BP_Door.uasset           # Door with lever
│   │   │   ├── BP_DoorLight.uasset      # Light button
│   │   │   └── BP_PowerSystem.uasset    # Power management
│   │   ├── Security/
│   │   │   ├── BP_Tablet.uasset         # Handheld tablet
│   │   │   ├── BP_SecurityCamera.uasset # Camera in each room
│   │   │   └── BP_CameraFeed.uasset     # Render target manager
│   │   ├── Animatronics/
│   │   │   ├── BP_AnimatronicBase.uasset # Parent class
│   │   │   ├── BP_Bonnie.uasset
│   │   │   ├── BP_Chica.uasset
│   │   │   ├── BP_Foxy.uasset
│   │   │   └── BP_Freddy.uasset
│   │   ├── Audio/
│   │   │   └── BP_AudioManager.uasset   # 3D spatial audio
│   │   └── UI/
│   │       ├── WBP_MainMenu.uasset      # Main menu widget
│   │       ├── WBP_HUD.uasset           # In-game HUD (power, time)
│   │       └── WBP_TabletUI.uasset      # Camera selection UI
│   ├── Characters/
│   │   ├── Freddy/                      # Imported from FNAF Plus
│   │   ├── Bonnie/
│   │   ├── Chica/
│   │   └── Foxy/
│   ├── Environment/
│   │   ├── Office/                      # Office meshes, materials
│   │   ├── Hallways/
│   │   └── Rooms/                       # All camera rooms
│   ├── Audio/
│   │   ├── Ambience/
│   │   ├── Animatronics/
│   │   ├── Music/
│   │   └── UI/
│   └── Materials/
│       ├── M_CameraFeed.uasset          # Post-process for camera look
│       └── M_NightmareOverlay.uasset    # Nightmare mode effects
└── Config/
    └── DefaultInput.ini                 # VR input mappings
```

---

## Phase 1: Project Setup & Asset Extraction

### Task 1: Install Required Tools

**Files:**
- N/A (software installation)

- [ ] **Step 1: Download and install Unreal Engine 5.3+**

Open Epic Games Launcher → Unreal Engine → Library → Install Engine 5.3 or newer.
Select these components:
- Starter Content: NO
- Templates: YES
- Target Platforms: Windows

- [ ] **Step 2: Download FModel for asset extraction**

Download from: https://fmodel.app/
Extract to: `C:\Tools\FModel\`

- [ ] **Step 3: Locate FNAF Plus installation**

Typical Steam location:
```
C:\Program Files (x86)\Steam\steamapps\common\Five Nights at Freddys Plus\
```

Find the `.pak` files in the game folder.

- [ ] **Step 4: Verify tools are working**

Run FModel, ensure it opens without errors.
Run Unreal Engine, ensure VR Preview works (requires SteamVR running).

---

### Task 2: Create UE5 VR Project

**Files:**
- Create: `FNAFPlusVR/FNAFPlusVR.uproject`

- [ ] **Step 1: Create new project from VR Template**

1. Open Unreal Engine
2. Games → VR Template
3. Project Name: `FNAFPlusVR`
4. Location: `C:\Users\valde\claude\vrmod\`
5. Blueprint (not C++)
6. Target Platform: Desktop
7. Quality: Maximum
8. Raytracing: OFF
9. Starter Content: OFF

- [ ] **Step 2: Configure VR settings**

Open `Edit → Project Settings`:

**Engine → Rendering:**
- Forward Shading: ON
- Anti-Aliasing Method: MSAA
- Mobile HDR: OFF

**Plugins:**
- OpenXR: ENABLED
- SteamVR: ENABLED
- Oculus VR: ENABLED

**Maps & Modes:**
- Default GameMode: None (we'll set later)

- [ ] **Step 3: Test VR Preview**

1. Start SteamVR
2. In UE5: VR Preview (Alt+P)
3. Verify you see the default VR hands
4. Exit preview

- [ ] **Step 4: Delete template content we don't need**

Delete from Content folder:
- VRTemplate/Maps/VRTemplateMap (keep as reference for now)
- VRTemplate/Blueprints (keep as reference)

Create our folder structure:
```
Content/
├── Maps/
├── Blueprints/
│   ├── Core/
│   ├── Player/
│   ├── Office/
│   ├── Security/
│   ├── Animatronics/
│   ├── Audio/
│   └── UI/
├── Characters/
├── Environment/
├── Audio/
└── Materials/
```

- [ ] **Step 5: Save and commit**

Save all. Create initial git commit:
```bash
cd C:\Users\valde\claude\vrmod\FNAFPlusVR
git init
git add .
git commit -m "Initial UE5 VR project setup"
```

---

### Task 3: Extract FNAF Plus Assets

**Files:**
- Output: `C:\Users\valde\claude\vrmod\ExtractedAssets\`

- [ ] **Step 1: Configure FModel**

1. Open FModel
2. Directory → Selector → Add Undetected Game
3. Name: FNAF Plus
4. Directory: `C:\Program Files (x86)\Steam\steamapps\common\Five Nights at Freddys Plus\`
5. UE Version: GAME_UE4_27 (or auto-detect)

- [ ] **Step 2: Load and explore assets**

1. Click the `.pak` file to load
2. Navigate Content tree
3. Identify key folders:
   - Characters (animatronics)
   - Environment (office, hallways)
   - Audio (sounds, music)
   - Textures

- [ ] **Step 3: Export animatronic models**

For each animatronic (Freddy, Bonnie, Chica, Foxy):
1. Right-click → Export → Model (.psk)
2. Export textures with model
3. Save to: `C:\Users\valde\claude\vrmod\ExtractedAssets\Characters\[Name]\`

Export:
- Skeletal meshes
- Textures (diffuse, normal, roughness)
- Animations (idle, walk, jumpscare)

- [ ] **Step 4: Export environment assets**

Export from Environment/Office:
- Desk, chair, fan
- Walls, floor, ceiling
- Doors (left, right)
- Windows
- Posters, decorations

Export from Environment/Hallways:
- All hallway segments
- Cameras (physical props)

Save to: `C:\Users\valde\claude\vrmod\ExtractedAssets\Environment\`

- [ ] **Step 5: Export audio**

Export ALL audio files:
- Ambient sounds
- Animatronic sounds (footsteps, screams)
- Music (Toreador March, etc.)
- UI sounds

Save to: `C:\Users\valde\claude\vrmod\ExtractedAssets\Audio\`

- [ ] **Step 6: Document extracted assets**

Create inventory file:
```
ExtractedAssets/
├── asset_inventory.txt    # List of all extracted files
├── Characters/
│   ├── Freddy/
│   │   ├── SK_Freddy.psk
│   │   ├── T_Freddy_D.png
│   │   └── ...
│   └── ...
├── Environment/
└── Audio/
```

---

### Task 4: Import Assets to UE5

**Files:**
- Import to: `Content/Characters/`, `Content/Environment/`, `Content/Audio/`

- [ ] **Step 1: Import animatronic skeletal meshes**

For each animatronic:
1. Content Browser → Import
2. Select .psk file
3. Import settings:
   - Skeletal Mesh: YES
   - Import Animations: YES
   - Material Import: Create New Materials
4. Save to `Content/Characters/[Name]/`

- [ ] **Step 2: Fix materials**

For each imported character:
1. Open material
2. Connect texture maps:
   - Base Color ← Diffuse texture
   - Normal ← Normal map
   - Roughness ← Roughness map
3. Save material

- [ ] **Step 3: Import environment meshes**

1. Import all static meshes from Environment folder
2. Set collision: Use Complex as Simple (for accuracy)
3. Generate LODs: Auto Generate
4. Save to `Content/Environment/`

- [ ] **Step 4: Import audio**

1. Import all .wav/.ogg files
2. Set spatialization:
   - Footsteps, animatronic sounds: Spatialization ON
   - Music, UI: Spatialization OFF (2D)
3. Create Sound Cues for complex sounds
4. Save to `Content/Audio/`

- [ ] **Step 5: Verify imports**

Open each asset, ensure:
- Meshes display correctly
- Materials look correct
- Animations play
- Audio plays

- [ ] **Step 6: Commit**

```bash
git add .
git commit -m "Import FNAF Plus assets"
```

---

## Phase 2: Core VR Framework

### Task 5: Create VR Player Pawn

**Files:**
- Create: `Content/Blueprints/Player/BP_VRPlayer.uasset`

- [ ] **Step 1: Create the Blueprint**

1. Content Browser → Blueprints/Player
2. Right-click → Blueprint Class → Pawn
3. Name: `BP_VRPlayer`

- [ ] **Step 2: Add VR components**

Open BP_VRPlayer, add components:
```
BP_VRPlayer (Pawn)
├── VROrigin (Scene Component)
│   ├── Camera (Camera Component)
│   │   - Lock to HMD: YES
│   ├── LeftController (Motion Controller Component)
│   │   - Motion Source: Left
│   │   └── LeftHand (Child Actor: BP_VRHand)
│   └── RightController (Motion Controller Component)
│       - Motion Source: Right
│       └── RightHand (Child Actor: BP_VRHand)
└── VignettePostProcess (Post Process Component)
    - Used for comfort vignette
```

- [ ] **Step 3: Configure camera**

Select Camera component:
- Field of View: 110
- Use Pawn Control Rotation: NO (VR handles this)
- Lock to HMD: YES

- [ ] **Step 4: Add seated calibration**

In Event Graph, add:
```
Event BeginPlay
    → Get Actor Location
    → Store as "SeatedPosition"

Function: RecalibrateSeated
    → Get HMD Location
    → Calculate offset from floor
    → Adjust VROrigin location
```

- [ ] **Step 5: Add panic button (pause)**

```
Input: Both Grips Pressed
    → If LeftGrip AND RightGrip
        → Set Game Paused: TRUE
        → Show Pause Menu
```

- [ ] **Step 6: Test in VR**

1. Place BP_VRPlayer in level
2. Set as Default Pawn in GameMode
3. VR Preview
4. Verify head tracking works
5. Verify controllers are tracked

- [ ] **Step 7: Commit**

```bash
git add .
git commit -m "Add VR player pawn with tracking"
```

---

### Task 6: Create VR Hand Blueprint

**Files:**
- Create: `Content/Blueprints/Player/BP_VRHand.uasset`

- [ ] **Step 1: Create the Blueprint**

1. Right-click → Blueprint Class → Actor
2. Name: `BP_VRHand`

- [ ] **Step 2: Add components**

```
BP_VRHand (Actor)
├── HandMesh (Skeletal Mesh Component)
│   - Use UE5 mannequin hand or custom
├── GrabSphere (Sphere Collision)
│   - Radius: 10
│   - Used for detecting interactables
└── PointerTrace (Scene Component)
    - Origin point for UI raycast
```

- [ ] **Step 3: Add variables**

```
Variables:
- bIsLeftHand (Boolean) - set by parent
- bIsGrabbing (Boolean)
- CurrentInteractable (Actor Reference)
- ControllerRef (Motion Controller Reference)
```

- [ ] **Step 4: Implement grab detection**

```
Event Tick:
    → Sphere Overlap Actors (GrabSphere)
    → Filter by Interface: BPI_Interactable
    → Get closest
    → If different from CurrentInteractable:
        → Call "OnHoverStart" on new
        → Call "OnHoverEnd" on old
        → Update CurrentInteractable
```

- [ ] **Step 5: Implement grip input**

```
Input: Grip Pressed
    → If CurrentInteractable is valid:
        → Call "OnGrabbed" on CurrentInteractable
        → Set bIsGrabbing = true
        → Play haptic feedback

Input: Grip Released
    → If bIsGrabbing:
        → Call "OnReleased" on CurrentInteractable
        → Set bIsGrabbing = false
```

- [ ] **Step 6: Implement trigger input (for UI)**

```
Input: Trigger Pressed
    → If CurrentInteractable is valid:
        → Call "OnTriggered" on CurrentInteractable
    → Else:
        → Line trace from PointerTrace
        → If hits Widget Component:
            → Simulate click
```

- [ ] **Step 7: Add haptic feedback function**

```
Function: PlayHaptic (Intensity: Float, Duration: Float)
    → Get Controller Reference
    → Play Haptic Effect
```

- [ ] **Step 8: Test**

1. VR Preview
2. Move hands near objects
3. Verify grip/trigger inputs register
4. Test haptic feedback

- [ ] **Step 9: Commit**

```bash
git add .
git commit -m "Add VR hand with grab/trigger interaction"
```

---

### Task 7: Create Interactable Interface

**Files:**
- Create: `Content/Blueprints/Core/BPI_Interactable.uasset`

- [ ] **Step 1: Create Blueprint Interface**

1. Right-click → Blueprints → Blueprint Interface
2. Name: `BPI_Interactable`

- [ ] **Step 2: Define interface functions**

Add these functions:
```
OnHoverStart (Hand: BP_VRHand)
    - Called when hand enters range

OnHoverEnd (Hand: BP_VRHand)
    - Called when hand leaves range

OnGrabbed (Hand: BP_VRHand)
    - Called when grip pressed

OnReleased (Hand: BP_VRHand)
    - Called when grip released

OnTriggered (Hand: BP_VRHand)
    - Called when trigger pressed

IsInteractable () → Boolean
    - Returns if currently interactable
```

- [ ] **Step 3: Commit**

```bash
git add .
git commit -m "Add interactable interface"
```

---

## Phase 3: Security Office Environment

### Task 8: Build Office Level

**Files:**
- Create: `Content/Maps/SecurityOffice.umap`

- [ ] **Step 1: Create new level**

1. File → New Level → Empty Level
2. Save as: `Content/Maps/SecurityOffice`

- [ ] **Step 2: Set up lighting**

Add to level:
- Directional Light (very dim, moonlight)
- Point Lights for:
  - Office overhead (flickering)
  - Hallway lights
  - Door lights (toggleable)
- Sky Light (minimal ambient)

Settings for horror atmosphere:
- All lights: Warm yellow tint
- Low intensity
- Cast Shadows: YES

- [ ] **Step 3: Place office geometry**

Using imported meshes or BSP for now:
- Floor (checker pattern)
- Walls (gray with red trim)
- Ceiling
- Desk in center
- Chair (player sits here)
- Fan on desk
- Posters on walls
- Door frames (left and right)
- Windows next to doors

- [ ] **Step 4: Place player start**

1. Add BP_VRPlayer to level (or PlayerStart)
2. Position at desk/chair location
3. Rotation facing forward

- [ ] **Step 5: Add NavMesh for AI**

1. Add NavMesh Bounds Volume covering:
   - Office
   - Hallways
   - All camera rooms
2. Build Navigation

- [ ] **Step 6: Test in VR**

1. VR Preview
2. Look around office
3. Verify scale feels correct (you're sitting)
4. Check lighting mood

- [ ] **Step 7: Commit**

```bash
git add .
git commit -m "Create security office level"
```

---

### Task 9: Create Door System

**Files:**
- Create: `Content/Blueprints/Office/BP_Door.uasset`

- [ ] **Step 1: Create Door Blueprint**

1. Right-click → Blueprint Class → Actor
2. Name: `BP_Door`
3. Add interface: `BPI_Interactable`

- [ ] **Step 2: Add components**

```
BP_Door (Actor)
├── DoorFrame (Static Mesh)
├── DoorPanel (Static Mesh)
│   - The actual door that moves
├── LeverPivot (Scene Component)
│   └── LeverMesh (Static Mesh)
│       - The pull lever
├── LeverCollision (Box Collision)
│   - Interactable area
├── DoorLight (Point Light)
│   - Red when closed, off when open
└── AudioComponent
    - Door sounds
```

- [ ] **Step 3: Add variables**

```
Variables:
- bIsClosed (Boolean) = false
- bIsJammed (Boolean) = false
- JamTimeRemaining (Float) = 0
- bIsLeftDoor (Boolean) - set in editor
- PowerDrainRate (Float) = 1.0 - % per second when closed
```

- [ ] **Step 4: Implement lever interaction**

```
Function: OnGrabbed (from BPI_Interactable)
    → If NOT bIsJammed:
        → Toggle bIsClosed
        → If bIsClosed:
            → Play Close Animation (door slides down)
            → Play Close Sound
            → Turn on DoorLight (red)
            → Notify PowerSystem
        → Else:
            → Play Open Animation
            → Play Open Sound
            → Turn off DoorLight
            → Notify PowerSystem
```

- [ ] **Step 5: Implement jam mechanic**

```
Function: JamDoor (Duration: Float)
    → Set bIsJammed = true
    → Set JamTimeRemaining = Duration
    → Force bIsClosed = false (door opens)
    → Play Jam Sound (metal grinding)

Event Tick:
    → If bIsJammed:
        → JamTimeRemaining -= DeltaTime
        → If JamTimeRemaining <= 0:
            → bIsJammed = false
```

- [ ] **Step 6: Add to level**

1. Place BP_Door at left doorway
2. Set bIsLeftDoor = true
3. Duplicate for right door
4. Set bIsLeftDoor = false

- [ ] **Step 7: Test in VR**

1. VR Preview
2. Reach for lever
3. Pull to close door
4. Verify door closes
5. Pull again to open

- [ ] **Step 8: Commit**

```bash
git add .
git commit -m "Add interactive door system"
```

---

### Task 10: Create Door Light Button

**Files:**
- Create: `Content/Blueprints/Office/BP_DoorLight.uasset`

- [ ] **Step 1: Create Blueprint**

1. Blueprint Class → Actor
2. Name: `BP_DoorLight`
3. Add interface: `BPI_Interactable`

- [ ] **Step 2: Add components**

```
BP_DoorLight (Actor)
├── ButtonMesh (Static Mesh)
│   - Physical button
├── ButtonCollision (Box Collision)
├── HallwayLight (Spot Light)
│   - Points into hallway
│   - Reveals animatronics at door
└── AudioComponent
    - Click sound
```

- [ ] **Step 3: Add variables**

```
Variables:
- bIsOn (Boolean) = false
- bIsLeftSide (Boolean)
- PowerDrainRate (Float) = 0.5
```

- [ ] **Step 4: Implement button press**

```
Function: OnTriggered (from BPI_Interactable)
    → Toggle bIsOn
    → If bIsOn:
        → Enable HallwayLight
        → Play Click Sound
        → Notify PowerSystem (start drain)
    → Else:
        → Disable HallwayLight
        → Notify PowerSystem (stop drain)

Function: OnGrabbed
    → Same as OnTriggered (both work)
```

- [ ] **Step 5: Add hold-to-keep-on behavior**

```
Function: OnReleased
    → Set bIsOn = false
    → Disable HallwayLight
    → Notify PowerSystem (stop drain)
```

Note: Light only stays on while button is held (like original FNAF).

- [ ] **Step 6: Place in level**

1. Place BP_DoorLight next to left door
2. Set bIsLeftSide = true
3. Aim HallwayLight into left hallway
4. Duplicate for right side

- [ ] **Step 7: Test in VR**

1. VR Preview
2. Press and hold light button
3. Verify light turns on
4. Release, verify light turns off

- [ ] **Step 8: Commit**

```bash
git add .
git commit -m "Add door light buttons"
```

---

### Task 11: Create Power System

**Files:**
- Create: `Content/Blueprints/Office/BP_PowerSystem.uasset`

- [ ] **Step 1: Create Blueprint**

1. Blueprint Class → Actor
2. Name: `BP_PowerSystem`

- [ ] **Step 2: Add variables**

```
Variables:
- CurrentPower (Float) = 100.0
- MaxPower (Float) = 100.0
- BaseDrainRate (Float) = 0.1 - passive drain per second
- DoorDrainRate (Float) = 1.0 - per door per second
- LightDrainRate (Float) = 0.5 - per light per second
- ChicaDrainRate (Float) = 1.67 - 5% per 3 seconds
- bLeftDoorClosed (Boolean)
- bRightDoorClosed (Boolean)
- bLeftLightOn (Boolean)
- bRightLightOn (Boolean)
- bChicaInElectricalRoom (Boolean)
- bBlackout (Boolean) = false
- GameModeRef (BP_GameMode)
```

- [ ] **Step 3: Implement power drain**

```
Event Tick:
    → If bBlackout: Return

    → Calculate total drain:
        TotalDrain = BaseDrainRate
        If bLeftDoorClosed: TotalDrain += DoorDrainRate
        If bRightDoorClosed: TotalDrain += DoorDrainRate
        If bLeftLightOn: TotalDrain += LightDrainRate
        If bRightLightOn: TotalDrain += LightDrainRate
        If bChicaInElectricalRoom: TotalDrain += ChicaDrainRate

    → CurrentPower -= TotalDrain * DeltaTime

    → If CurrentPower <= 0:
        → CurrentPower = 0
        → TriggerBlackout()
```

- [ ] **Step 4: Implement blackout**

```
Function: TriggerBlackout
    → Set bBlackout = true
    → Notify all doors to open and disable
    → Disable all lights
    → Notify GameMode: OnBlackout()
```

- [ ] **Step 5: Add interface functions for doors/lights**

```
Function: SetDoorState (bIsLeft: Boolean, bIsClosed: Boolean)
    → If bIsLeft:
        → bLeftDoorClosed = bIsClosed
    → Else:
        → bRightDoorClosed = bIsClosed

Function: SetLightState (bIsLeft: Boolean, bIsOn: Boolean)
    → If bIsLeft:
        → bLeftLightOn = bIsOn
    → Else:
        → bRightLightOn = bIsOn

Function: SetChicaInElectricalRoom (bIsIn: Boolean)
    → bChicaInElectricalRoom = bIsIn
```

- [ ] **Step 6: Add getter for UI**

```
Function: GetPowerPercent () → Float
    → Return CurrentPower / MaxPower * 100
```

- [ ] **Step 7: Place in level**

1. Add BP_PowerSystem to level
2. It's a manager, doesn't need visible position

- [ ] **Step 8: Connect doors and lights**

Update BP_Door and BP_DoorLight:
- On state change, find BP_PowerSystem and call appropriate function

- [ ] **Step 9: Test**

1. Play in editor
2. Close both doors
3. Watch power drain in debug
4. Verify blackout triggers at 0%

- [ ] **Step 10: Commit**

```bash
git add .
git commit -m "Add power system with drain mechanics"
```

---

## Phase 4: Camera/Tablet System

### Task 12: Create Security Camera

**Files:**
- Create: `Content/Blueprints/Security/BP_SecurityCamera.uasset`

- [ ] **Step 1: Create Blueprint**

1. Blueprint Class → Actor
2. Name: `BP_SecurityCamera`

- [ ] **Step 2: Add components**

```
BP_SecurityCamera (Actor)
├── CameraMesh (Static Mesh)
│   - Physical camera prop
├── CaptureComponent (Scene Capture Component 2D)
│   - Captures what camera sees
├── CameraPivot (Scene Component)
│   - For rotation/panning
└── CameraID (Text Render)
    - Shows "CAM 1A" etc.
```

- [ ] **Step 3: Add variables**

```
Variables:
- CameraName (String) = "1A"
- RenderTarget (Texture Render Target 2D)
- MinPanAngle (Float) = -45
- MaxPanAngle (Float) = 45
- CurrentPanAngle (Float) = 0
- bIsActive (Boolean) = false
```

- [ ] **Step 4: Configure capture component**

```
Scene Capture Component 2D settings:
- Texture Target: RenderTarget (create per camera)
- Capture Source: Final Color (HDR)
- Resolution: 512x512
- Capture Every Frame: NO (only when active)
```

- [ ] **Step 5: Implement activation**

```
Function: ActivateCamera
    → Set bIsActive = true
    → CaptureComponent.bCaptureEveryFrame = true

Function: DeactivateCamera
    → Set bIsActive = false
    → CaptureComponent.bCaptureEveryFrame = false
```

- [ ] **Step 6: Implement pan (scrubber)**

```
Function: SetPanAngle (Angle: Float)
    → CurrentPanAngle = Clamp(Angle, MinPanAngle, MaxPanAngle)
    → CameraPivot.SetRelativeRotation(0, CurrentPanAngle, 0)
```

- [ ] **Step 7: Place cameras in level**

Create 13 cameras at these locations:
1. Show Stage (1A)
2. Dining Area (1B)
3. Backstage (1C)
4. Pirate Cove (2A)
5. West Hall A (2B)
6. West Hall B (3)
7. Supply Closet (4A)
8. East Hall A (4B)
9. East Hall B (5)
10. Restrooms (6)
11. Kitchen (7) - audio only
12. West Hall Corner (left door)
13. East Hall Corner (right door)

- [ ] **Step 8: Commit**

```bash
git add .
git commit -m "Add security cameras with capture"
```

---

### Task 13: Create Tablet Blueprint

**Files:**
- Create: `Content/Blueprints/Security/BP_Tablet.uasset`
- Create: `Content/Blueprints/UI/WBP_TabletUI.uasset`

- [ ] **Step 1: Create Tablet Blueprint**

1. Blueprint Class → Actor
2. Name: `BP_Tablet`

- [ ] **Step 2: Add components**

```
BP_Tablet (Actor)
├── TabletMesh (Static Mesh)
│   - Tablet model
├── TabletScreen (Widget Component)
│   - Displays WBP_TabletUI
├── GripPoint (Scene Component)
│   - Where hand attaches
└── AudioComponent
    - Static/switch sounds
```

- [ ] **Step 3: Create Tablet UI Widget**

Create `WBP_TabletUI`:
```
Canvas Panel
├── CameraFeed (Image)
│   - Shows render target
├── CameraButtons (Wrap Box)
│   └── Button per camera
├── Scrubber (Slider)
│   - Horizontal pan control
├── StaticOverlay (Image)
│   - Scanline/noise effect
└── ZoomIndicator (Text)
    - Shows when zoomed on animatronic
```

- [ ] **Step 4: Add tablet variables**

```
Variables:
- CurrentCameraIndex (Integer) = 0
- AllCameras (Array of BP_SecurityCamera)
- bIsActive (Boolean) = false
- ZoomedAnimatronic (BP_AnimatronicBase) = null
```

- [ ] **Step 5: Implement tablet activation**

```
Function: ActivateTablet
    → Set bIsActive = true
    → Show TabletScreen
    → Activate current camera
    → Play "flip up" sound

Function: DeactivateTablet
    → Set bIsActive = false
    → Hide TabletScreen
    → Deactivate current camera
    → Release any zoomed animatronic
    → Play "flip down" sound
```

- [ ] **Step 6: Implement camera switching**

```
Function: SwitchToCamera (Index: Integer)
    → If Index == CurrentCameraIndex: Return
    → Deactivate AllCameras[CurrentCameraIndex]
    → CurrentCameraIndex = Index
    → Activate AllCameras[CurrentCameraIndex]
    → Play static sound
    → Flash static overlay briefly
    → Update CameraFeed to new render target
```

- [ ] **Step 7: Implement scrubber**

```
Event: OnScrubberValueChanged (Value: Float)
    → NewAngle = Lerp(MinPan, MaxPan, Value)
    → AllCameras[CurrentCameraIndex].SetPanAngle(NewAngle)
```

- [ ] **Step 8: Implement zoom/freeze**

```
Function: TryZoomAtPoint (ScreenPosition: Vector2D)
    → Convert screen position to world ray
    → Trace from camera
    → If hits animatronic:
        → Set ZoomedAnimatronic = HitAnimatronic
        → Call Animatronic.OnZoomed()
        → Show ZoomIndicator
        → Return true
    → Return false

Function: ReleaseZoom
    → If ZoomedAnimatronic != null:
        → Call ZoomedAnimatronic.OnZoomReleased()
        → ZoomedAnimatronic = null
        → Hide ZoomIndicator
```

- [ ] **Step 9: Attach to player**

In BP_VRPlayer, add logic:
```
Event Tick:
    → Get left hand height relative to head
    → If hand is raised above threshold AND trigger held:
        → If NOT tablet active:
            → ActivateTablet()
            → Attach tablet to left hand
    → Else:
        → If tablet active:
            → DeactivateTablet()
```

- [ ] **Step 10: Test in VR**

1. VR Preview
2. Raise left hand
3. Hold trigger
4. Verify tablet appears
5. Test camera buttons
6. Test scrubber

- [ ] **Step 11: Commit**

```bash
git add .
git commit -m "Add tablet with camera system"
```

---

## Phase 5: Animatronic AI

### Task 14: Create Animatronic Base Class

**Files:**
- Create: `Content/Blueprints/Animatronics/BP_AnimatronicBase.uasset`

- [ ] **Step 1: Create Blueprint**

1. Blueprint Class → Character (for movement)
2. Name: `BP_AnimatronicBase`

- [ ] **Step 2: Add components**

```
BP_AnimatronicBase (Character)
├── SkeletalMesh (from imported assets)
├── AudioComponent
│   - Footsteps, ambient sounds
├── JumpscareTimeline
│   - For jumpscare animation
└── AIController (will be set)
```

- [ ] **Step 3: Add variables**

```
Variables:
- AnimatronicName (String)
- AILevel (Integer) = 0-20
- bIsActive (Boolean) = false
- bIsFrozen (Boolean) = false
- FrozenTimeRemaining (Float)
- CurrentRoom (String)
- MovementCooldown (Float)
- bCanKill (Boolean) = true
- JumpscareAnimation (Anim Montage)
- DifficultyMultiplier (Float) = 1.0
```

- [ ] **Step 4: Implement freeze mechanic**

```
Function: OnZoomed
    → Set bIsFrozen = true
    → FrozenTimeRemaining = 999 (indefinite while zoomed)
    → Stop any movement

Function: OnZoomReleased
    → Set bIsFrozen = false
    → Resume AI behavior

Event Tick:
    → If bIsFrozen AND FrozenTimeRemaining < 999:
        → FrozenTimeRemaining -= DeltaTime
        → If FrozenTimeRemaining <= 0:
            → bIsFrozen = false
```

- [ ] **Step 5: Implement movement framework**

```
Function: TryMove
    → If bIsFrozen: Return false
    → If MovementCooldown > 0: Return false
    → Calculate movement chance based on AILevel
    → Roll random
    → If success:
        → Move to next room in path
        → Reset MovementCooldown
        → Play footstep sound
        → Return true
    → Return false
```

- [ ] **Step 6: Implement jumpscare**

```
Function: TriggerJumpscare
    → If NOT bCanKill: Return
    → Notify GameMode: OnPlayerKilled(self)
    → Play JumpscareAnimation
    → Move in front of player camera
    → Play jumpscare sound
    → After animation: Trigger game over
```

- [ ] **Step 7: Implement room tracking**

```
Function: SetCurrentRoom (RoomName: String)
    → CurrentRoom = RoomName
    → If RoomName == "LeftDoor" OR "RightDoor":
        → Check if door is closed
        → If open: Schedule jumpscare

Function: GetCurrentRoom () → String
    → Return CurrentRoom
```

- [ ] **Step 8: Commit**

```bash
git add .
git commit -m "Add animatronic base class"
```

---

### Task 15: Create Bonnie AI

**Files:**
- Create: `Content/Blueprints/Animatronics/BP_Bonnie.uasset`

- [ ] **Step 1: Create Blueprint**

1. Blueprint Class → BP_AnimatronicBase
2. Name: `BP_Bonnie`

- [ ] **Step 2: Set Bonnie-specific properties**

```
Variables:
- AnimatronicName = "Bonnie"
- MovementPath = ["ShowStage", "DiningArea", "Backstage", "WestHallA", "WestHallB", "WestHallCorner", "LeftDoor"]
- CurrentPathIndex = 0
```

- [ ] **Step 3: Assign Bonnie mesh and materials**

1. Set SkeletalMesh to imported Bonnie mesh
2. Apply Bonnie materials

- [ ] **Step 4: Implement Bonnie's movement**

```
Function: TryMove (override)
    → Call Parent.TryMove()
    → If success:
        → CurrentPathIndex++
        → If CurrentPathIndex >= PathLength:
            → We're at door, handle door logic
        → Else:
            → SetCurrentRoom(MovementPath[CurrentPathIndex])
```

- [ ] **Step 5: Implement door jamming**

```
Function: AttemptDoorJam
    → If CurrentRoom == "LeftDoor":
        → Get LeftDoor reference
        → If door is open:
            → Roll chance based on AILevel
            → If success:
                → Call Door.JamDoor(5.0)
                → Play jam sound
```

- [ ] **Step 6: Implement camera jumpscare (non-lethal)**

```
Function: OnZoomed (override)
    → Call Parent.OnZoomed()
    → Roll small chance for camera scare
    → If triggered:
        → Play camera static burst
        → Flash Bonnie face on screen briefly
        → Play distorted sound
```

- [ ] **Step 7: Implement AI tick**

```
Event Tick:
    → If NOT bIsActive: Return
    → MovementCooldown -= DeltaTime
    → If MovementCooldown <= 0:
        → TryMove()
        → MovementCooldown = CalculateCooldown()

Function: CalculateCooldown () → Float
    → Base = 5.0 seconds
    → Reduction = AILevel * 0.2
    → Return Max(Base - Reduction, 1.0) / DifficultyMultiplier
```

- [ ] **Step 8: Place in level**

1. Place BP_Bonnie at Show Stage position
2. Configure starting values

- [ ] **Step 9: Test**

1. Play in editor
2. Set AILevel high for testing
3. Watch Bonnie move through rooms
4. Test camera freezing
5. Test door interaction

- [ ] **Step 10: Commit**

```bash
git add .
git commit -m "Add Bonnie AI"
```

---

### Task 16: Create Chica AI

**Files:**
- Create: `Content/Blueprints/Animatronics/BP_Chica.uasset`

- [ ] **Step 1: Create Blueprint**

1. Blueprint Class → BP_AnimatronicBase
2. Name: `BP_Chica`

- [ ] **Step 2: Set Chica-specific properties**

```
Variables:
- AnimatronicName = "Chica"
- MovementPath = ["ShowStage", "DiningArea", "Restrooms", "EastHallA", "EastHallB", "EastHallCorner", "RightDoor"]
- ElectricalRoomPath = ["Backstage", "ElectricalRoom"]
- bJawBroken (Boolean) = false
- bInElectricalRoom (Boolean) = false
- ElectricalRoomTimer (Float)
```

- [ ] **Step 3: Implement jaw break event (Night 3)**

```
Function: TriggerJawBreakEvent
    → If bJawBroken: Return
    → Play jaw break animation
    → Play horrific sound
    → Swap to broken jaw mesh/morph target
    → Set bJawBroken = true
    → Become more aggressive (AILevel += 3)
```

- [ ] **Step 4: Implement electrical room behavior**

```
Function: TryMoveToElectricalRoom
    → If NOT bJawBroken: Return false
    → Roll chance
    → If success:
        → Deviate from normal path
        → Move to Electrical Room
        → bInElectricalRoom = true
        → Notify PowerSystem.SetChicaInElectricalRoom(true)
        → ElectricalRoomTimer = 3.0

Event Tick (addition):
    → If bInElectricalRoom:
        → If being observed on camera:
            → ElectricalRoomTimer -= DeltaTime * 2 (leaves faster)
        → Else:
            → ElectricalRoomTimer -= DeltaTime
        → If ElectricalRoomTimer <= 0:
            → LeaveElectricalRoom()

Function: LeaveElectricalRoom
    → bInElectricalRoom = false
    → Notify PowerSystem.SetChicaInElectricalRoom(false)
    → Return to normal path
```

- [ ] **Step 5: Override camera observation**

```
Function: OnZoomed (override)
    → Call Parent.OnZoomed()
    → If bInElectricalRoom:
        → Speed up leaving (handled in tick)
```

- [ ] **Step 6: Place in level**

1. Place BP_Chica at Show Stage position
2. Configure starting values

- [ ] **Step 7: Test**

1. Test movement along east side
2. Trigger jaw break, verify visual change
3. Test electrical room drain
4. Verify camera observation makes her leave

- [ ] **Step 8: Commit**

```bash
git add .
git commit -m "Add Chica AI with electrical room mechanic"
```

---

### Task 17: Create Foxy AI

**Files:**
- Create: `Content/Blueprints/Animatronics/BP_Foxy.uasset`

- [ ] **Step 1: Create Blueprint**

1. Blueprint Class → BP_AnimatronicBase
2. Name: `BP_Foxy`

- [ ] **Step 2: Set Foxy-specific properties**

```
Variables:
- AnimatronicName = "Foxy"
- Phase (Enum: InCove, Peeking, Ready, Running, Hiding)
- AggressionLevel (Float) = 0
- AggressionIncreaseRate (Float) = 0.5 per second not observed
- LastObservedTime (Float)
- HidingLocation (String)
- RunSpeed (Float) = 1000
```

- [ ] **Step 3: Implement Phase 1 (Pirate Cove)**

```
Function: UpdatePhase1
    → If NOT being observed:
        → AggressionLevel += AggressionIncreaseRate * DeltaTime

    → If AggressionLevel >= 25:
        → Phase = Peeking (curtain parts slightly)
    → If AggressionLevel >= 50:
        → Phase = Ready (fully visible)
    → If AggressionLevel >= 75:
        → Phase = Running
        → StartRun()
```

- [ ] **Step 4: Implement running**

```
Function: StartRun
    → Play run animation
    → Play running sound (getting louder)
    → Move toward left door at RunSpeed
    → On arrival:
        → If door closed:
            → Bang on door
            → Drain 5% power
            → Return to Pirate Cove
            → Reset AggressionLevel
        → If door open:
            → TriggerJumpscare()
```

- [ ] **Step 5: Implement Phase 2 (Hiding)**

```
Function: EnterPhase2
    → Phase = Hiding
    → Choose random hallway (East or West)
    → Teleport to hiding spot
    → Set HidingLocation

Function: UpdatePhase2
    → If observed:
        → Play freak out animation
        → Return to Pirate Cove
        → Reset AggressionLevel
    → Else:
        → HideTimer -= DeltaTime
        → If HideTimer <= 0:
            → Rush from current location
            → Check appropriate door
```

- [ ] **Step 6: Implement Night 4 escape event**

```
Function: TriggerEscapeEvent
    → bCanKill = false (not a threat)
    → Move toward Entrance
    → Play child scream audio
    → Once at entrance:
        → Disappear
        → bIsActive = false for rest of night
```

- [ ] **Step 7: Implement camera observation**

```
Function: OnZoomed (override)
    → Call Parent.OnZoomed()
    → If Phase == InCove/Peeking/Ready:
        → AggressionLevel -= 10 (reset some progress)
    → If Phase == Hiding:
        → TriggerFreakOut()
```

- [ ] **Step 8: Place in level**

1. Place BP_Foxy at Pirate Cove
2. Set up curtain mesh with blend shapes for phases

- [ ] **Step 9: Test**

1. Don't observe Foxy, watch aggression build
2. Test run sequence
3. Test door block
4. Test hiding phase
5. Test camera freakout

- [ ] **Step 10: Commit**

```bash
git add .
git commit -m "Add Foxy AI with two phases"
```

---

### Task 18: Create Freddy AI

**Files:**
- Create: `Content/Blueprints/Animatronics/BP_Freddy.uasset`

- [ ] **Step 1: Create Blueprint**

1. Blueprint Class → BP_AnimatronicBase
2. Name: `BP_Freddy`

- [ ] **Step 2: Set Freddy-specific properties**

```
Variables:
- AnimatronicName = "Freddy"
- bOnlyMovesInDark (Boolean) = true
- LaughCooldown (Float)
- bNight5LungeEnabled (Boolean) = false
- CanVisitRooms = [all rooms except Pirate Cove]
```

- [ ] **Step 3: Implement darkness-based movement**

```
Function: TryMove (override)
    → If bOnlyMovesInDark:
        → If tablet is up: Return false
        → If any light is on in current room: Return false
    → Call Parent.TryMove()
```

- [ ] **Step 4: Implement laugh mechanic**

```
Function: OnMoved
    → Roll chance for laugh
    → If triggered:
        → Play Freddy's laugh (positioned in 3D)
        → This gives audio hint of his location
```

- [ ] **Step 5: Implement Night 5 lunge**

```
Function: AttemptLunge
    → If NOT bNight5LungeEnabled: Return
    → If at door AND door is open:
        → Start lunge animation
        → Freddy grabs door frame
        → Give player 200ms to close door
        → If player closes in time:
            → Play door-slam-on-hands animation
            → Freddy retreats
        → Else:
            → TriggerJumpscare()
```

- [ ] **Step 6: Implement blackout behavior**

```
Function: OnBlackout
    → Start Toreador March music
    → Wait random 2-10 seconds after music stops
    → Roll survival chance (based on time remaining to 6AM)
    → If fail:
        → TriggerJumpscare()
```

- [ ] **Step 7: Make Freddy smarter**

```
Function: ChooseNextRoom
    → Unlike others, Freddy doesn't follow fixed path
    → Prioritize rooms closer to player
    → Avoid rooms being observed
    → Can backtrack
    → Sometimes skip rooms
```

- [ ] **Step 8: Place in level**

1. Place BP_Freddy at Show Stage
2. Configure Night 5 lunge to enable based on GameMode

- [ ] **Step 9: Test**

1. Keep tablet up, verify Freddy doesn't move
2. Put tablet down, verify movement
3. Listen for laugh audio cues
4. Test Night 5 lunge mechanic
5. Test blackout sequence

- [ ] **Step 10: Commit**

```bash
git add .
git commit -m "Add Freddy AI - most complex behavior"
```

---

## Phase 6: Game Loop

### Task 19: Create Game Mode

**Files:**
- Create: `Content/Blueprints/Core/BP_GameMode.uasset`
- Create: `Content/Blueprints/Core/BP_GameState.uasset`

- [ ] **Step 1: Create Game State (persistent data)**

```
BP_GameState Variables:
- CurrentNight (Integer) = 1
- CurrentMode (Enum: Normal, Nightmare)
- bNight6Unlocked (Boolean) = false
- bImpossibleNightUnlocked (Boolean) = false
- ImpossibleNightAttempts (Integer) = 0
- ImpossibleNightWinWindow (Integer) = 0 (random 3-7)
- bTrueSurvivorUnlocked (Boolean) = false

SaveGame Functions:
- SaveProgress()
- LoadProgress()
```

- [ ] **Step 2: Create Game Mode**

```
BP_GameMode Variables:
- CurrentHour (Float) = 0 (12AM)
- NightDuration (Float) = 360 seconds (6 minutes real time)
- bNightComplete (Boolean) = false
- bPlayerDead (Boolean) = false
- ActiveAnimatronics (Array)
- DifficultyMultiplier (Float) = 1.0
```

- [ ] **Step 3: Implement night time progression**

```
Event Tick:
    → If bNightComplete OR bPlayerDead: Return

    → CurrentHour += (6.0 / NightDuration) * DeltaTime

    → If CurrentHour >= 6:
        → OnNightComplete()
```

- [ ] **Step 4: Implement win condition**

```
Function: OnNightComplete
    → Set bNightComplete = true
    → Deactivate all animatronics
    → Play "6 AM" chime
    → Show victory screen
    → Update GameState:
        → If CurrentNight == 5: Unlock Night 6
        → If CurrentNight == 6 AND Mode == Nightmare: Unlock IMPOSSIBLE
    → Save progress
```

- [ ] **Step 5: Implement lose condition**

```
Function: OnPlayerKilled (Killer: BP_AnimatronicBase)
    → Set bPlayerDead = true
    → Let jumpscare play
    → After jumpscare:
        → Show game over screen
        → If IMPOSSIBLE NIGHT:
            → Reset win window
            → Generate new random window (3-7)
        → Option to retry or quit
```

- [ ] **Step 6: Implement difficulty scaling**

```
Function: ConfigureNight (Night: Integer, Mode: Enum)
    → Set AI levels for each animatronic:

    Night 1 Normal:
        Bonnie = 2, Chica = 0, Foxy = 0, Freddy = 0

    Night 2 Normal:
        Bonnie = 4, Chica = 0, Foxy = 2, Freddy = 0

    Night 3 Normal:
        Bonnie = 5, Chica = 3, Foxy = 3, Freddy = 1
        → Trigger Chica jaw break

    Night 4 Normal:
        Bonnie = 6, Chica = 5, Foxy = 5, Freddy = 3
        → Trigger Foxy escape

    Night 5 Normal:
        Bonnie = 8, Chica = 7, Foxy = 7, Freddy = 5
        → Enable Freddy lunge

    Night 6:
        All = 15, DifficultyMultiplier = 1.5
        StartPower = 50

    IMPOSSIBLE NIGHT:
        All = 20, DifficultyMultiplier = 2.0
        Apply invisible buffs if not in win window
```

- [ ] **Step 7: Implement IMPOSSIBLE NIGHT logic**

```
Function: StartImpossibleNight
    → ImpossibleNightAttempts++

    → If ImpossibleNightWinWindow == 0:
        → ImpossibleNightWinWindow = Random(3, 7)

    → bIsWinnable = (Attempts >= 3 AND Attempts <= WinWindow)

    → If NOT bIsWinnable:
        → Apply invisible animatronic buffs:
            → +0.5 second reaction speed
            → +5% power drain
    → Else:
        → Normal (but extremely hard) difficulty
```

- [ ] **Step 8: Set as default GameMode**

1. Project Settings → Maps & Modes
2. Default GameMode: BP_GameMode

- [ ] **Step 9: Test**

1. Start Night 1, verify time progresses
2. Survive to 6AM, verify win
3. Get killed, verify game over
4. Verify difficulty increases

- [ ] **Step 10: Commit**

```bash
git add .
git commit -m "Add game mode with night progression"
```

---

### Task 20: Create Blackout Sequence

**Files:**
- Modify: `Content/Blueprints/Office/BP_PowerSystem.uasset`
- Modify: `Content/Blueprints/Core/BP_GameMode.uasset`

- [ ] **Step 1: Enhance blackout in PowerSystem**

```
Function: TriggerBlackout (updated)
    → Set bBlackout = true
    → Disable all office lights
    → Force all doors open
    → Notify GameMode.OnBlackout()
```

- [ ] **Step 2: Implement blackout sequence in GameMode**

```
Function: OnBlackout
    → If IMPOSSIBLE NIGHT:
        → Instant game over
        → Freddy jumpscare immediately
        → Return

    → StartBlackoutSequence()

Function: StartBlackoutSequence
    → All other animatronics: Deactivate
    → Get Freddy reference
    → Freddy.PlayToreadorMarch()
    → Wait for music to end
    → Wait random 2-10 seconds
    → Calculate survival chance:
        → TimeRemaining = 6 - CurrentHour
        → ChancePerSecond = 0.2
        → While TimeRemaining > 0:
            → Roll chance
            → If fail: Freddy.TriggerJumpscare(); Return
            → Wait 1 second
            → TimeRemaining -= 1 second equivalent
    → If survived: Continue to 6AM
```

- [ ] **Step 3: Add visual effects**

```
During Blackout:
    → Screen goes very dark
    → Only Freddy's eyes visible (faint glow)
    → Music box audio
    → Player cannot interact with anything
```

- [ ] **Step 4: Test**

1. Drain all power manually
2. Verify blackout triggers
3. Verify music plays
4. Test survival vs death outcomes
5. Verify IMPOSSIBLE NIGHT instant death

- [ ] **Step 5: Commit**

```bash
git add .
git commit -m "Add blackout sequence"
```

---

## Phase 7: Nightmare Mode & IMPOSSIBLE NIGHT

### Task 21: Create Nightmare Mode Variants

**Files:**
- Create: `Content/Materials/M_NightmareOverlay.uasset`
- Modify: Various Blueprints

- [ ] **Step 1: Create Nightmare post-process material**

```
Material: M_NightmareOverlay
- Desaturation: 0.3
- Vignette: Strong
- Film grain: High
- Color tint: Slightly red/brown
- Contrast: Boosted
```

- [ ] **Step 2: Create Nightmare environment variants**

Duplicate key environment materials:
- Add dirt/grime overlays
- Darken colors
- Add blood stain decals in some areas
- Flickering lights more intense

- [ ] **Step 3: Create Nightmare animatronic variants**

For each animatronic, create damaged version:
- Expose endoskeleton in places
- Darker, dirtier textures
- More menacing eye glow
- Twitchier animations

- [ ] **Step 4: Implement mode switching in GameMode**

```
Function: SetGameMode (Mode: Enum)
    → CurrentMode = Mode
    → If Mode == Nightmare:
        → Apply NightmareOverlay post-process
        → Swap to nightmare environment materials
        → Swap to nightmare animatronic meshes
        → DifficultyMultiplier = 1.3
        → Enable nightmare audio
```

- [ ] **Step 5: Implement nightmare audio**

```
When Nightmare Mode:
    → Add whisper audio layer (random intervals)
    → Add heartbeat (increases when animatronics near)
    → Distort Toreador March
    → Add metal scraping ambient
    → Add breathing sounds
```

- [ ] **Step 6: Implement enhanced jumpscares**

```
Function: TriggerJumpscare (updated)
    → If Nightmare Mode:
        → Longer duration (2s vs 1s)
        → Closer to face
        → More screen shake
        → Distorted audio
        → Brief flash images after
```

- [ ] **Step 7: Test Nightmare Mode**

1. Start game in Nightmare Mode
2. Verify visual changes
3. Verify audio changes
4. Verify difficulty increase
5. Get jumpscared, verify enhanced version

- [ ] **Step 8: Commit**

```bash
git add .
git commit -m "Add Nightmare Mode variants"
```

---

### Task 22: Implement IMPOSSIBLE NIGHT

**Files:**
- Modify: `Content/Blueprints/Core/BP_GameMode.uasset`
- Modify: `Content/Blueprints/Core/BP_GameState.uasset`

- [ ] **Step 1: Add IMPOSSIBLE NIGHT to GameState**

```
Additional Variables:
- ImpossibleAttempts (Integer)
- ImpossibleWinWindowStart (Integer) - random 3-7
- ImpossibleWinWindowEnd (Integer) - start + random 0-4
- bImpossibleCompleted (Boolean)
```

- [ ] **Step 2: Implement attempt tracking**

```
Function: StartImpossibleNight
    → ImpossibleAttempts++
    → Save immediately (can't quit to reset)

    → bInWinWindow = (Attempts >= WinWindowStart AND Attempts <= WinWindowEnd)

    → If NOT bInWinWindow:
        → ApplyImpossibleDebuffs()

    → ConfigureImpossibleDifficulty()

Function: OnImpossibleFailed
    → If was in win window:
        → Generate new window (3-7 more attempts)
        → WinWindowStart = CurrentAttempts + Random(3,7)
        → WinWindowEnd = WinWindowStart + Random(0,4)
```

- [ ] **Step 3: Implement invisible debuffs**

```
Function: ApplyImpossibleDebuffs
    → For each animatronic:
        → ReactionTimeReduction = 0.5 seconds
        → These debuffs make it literally impossible
        → Player won't know they're active

Function: RemoveImpossibleDebuffs
    → Reset all to normal (hard) values
```

- [ ] **Step 4: Tune power for 1% remaining**

```
IMPOSSIBLE NIGHT Power Tuning:
    → Calculate exact power needed for perfect run
    → Total required door closes: X
    → Total required light uses: Y
    → Foxy blocks: Z
    → Set drain rates so: X + Y + Z = 99% power used
    → Frame perfect play = exactly 1% remaining
```

- [ ] **Step 5: Implement IMPOSSIBLE-specific audio**

```
IMPOSSIBLE NIGHT Audio:
    → Dead silence periods (all ambient cuts out)
    → Reverse audio clips (creepy whispers backwards)
    → High-pitched tinnitus when stressed
    → Heartbeat synced to actual danger
```

- [ ] **Step 6: Implement victory sequence**

```
Function: OnImpossibleComplete
    → Set bTrueSurvivorUnlocked = true
    → Play special ending cutscene
    → Award "TRUE SURVIVOR" achievement
    → Unlock Extras menu
    → Save all progress
```

- [ ] **Step 7: Test IMPOSSIBLE NIGHT**

1. Unlock by beating Night 6 Nightmare
2. Verify attempt tracking persists
3. Verify first 2 attempts are impossible
4. Verify attempts 3-7 are possible (barely)
5. Verify perfect run ends with ~1% power

- [ ] **Step 8: Commit**

```bash
git add .
git commit -m "Add IMPOSSIBLE NIGHT with attempt tracking"
```

---

## Phase 8: Audio & Polish

### Task 23: Implement 3D Spatial Audio

**Files:**
- Create: `Content/Blueprints/Audio/BP_AudioManager.uasset`

- [ ] **Step 1: Create Audio Manager**

```
BP_AudioManager
- Manages all game audio
- Handles spatial positioning
- Manages audio layers
```

- [ ] **Step 2: Configure spatial audio settings**

```
For each spatial sound:
- Attenuation: Use custom curve
- Spatialization: Binaural
- Occlusion: Enable (walls block sound)
- Reverb: Enable (different per room)
```

- [ ] **Step 3: Implement footstep system**

```
In each Animatronic:
- OnFootstep():
    → Get floor material
    → Play appropriate sound
    → Position at foot location
    → Apply attenuation

Sound varies by:
- Distance (louder when close)
- Material (metal, tile, carpet)
- Speed (walking vs running)
```

- [ ] **Step 4: Implement ambient audio**

```
Office Ambience:
- Fan spinning (constant)
- Electronic hum
- Clock ticking
- Distant sounds from pizzeria

Nightmare Additions:
- Whispers (random position)
- Breathing
- Creaks and groans
- Distant screams
```

- [ ] **Step 5: Implement directional cues**

```
Critical Audio Cues:
- Footsteps in left hall → Left ear emphasis
- Footsteps in right hall → Right ear emphasis
- Foxy running → Doppler effect as approaches
- Freddy laugh → Positioned where he is
```

- [ ] **Step 6: Test**

1. Close eyes in VR
2. Listen for directional footsteps
3. Verify you can locate animatronics by sound
4. Test with headphones

- [ ] **Step 7: Commit**

```bash
git add .
git commit -m "Add 3D spatial audio system"
```

---

### Task 24: Implement Jumpscares

**Files:**
- Modify: `Content/Blueprints/Animatronics/BP_AnimatronicBase.uasset`

- [ ] **Step 1: Create jumpscare camera**

```
In BP_VRPlayer:
- Add JumpscareCamera (Camera Component)
- Hidden by default
- Used to lock view during jumpscare
```

- [ ] **Step 2: Implement base jumpscare**

```
Function: TriggerJumpscare (in BP_AnimatronicBase)
    → Disable player input
    → Get player head position
    → Teleport animatronic to ~30cm from face
    → Face toward player
    → Play jumpscare animation
    → Play scream audio
    → Add screen effects:
        → Camera shake
        → Flash
        → Blood splatter overlay (brief)
    → Wait for animation end
    → Fade to black
    → Trigger game over
```

- [ ] **Step 3: Create per-animatronic jumpscares**

```
Bonnie Jumpscare:
- Lunges from left
- Guitar sound distortion

Chica Jumpscare:
- "Let's Eat" bib in face
- Kitchen sounds

Foxy Jumpscare:
- Running impact
- Pirate growl

Freddy Jumpscare:
- Music box ends
- Slower, more deliberate
```

- [ ] **Step 4: Implement Nightmare jumpscare variants**

```
Nightmare Enhancements:
- Duration: 2 seconds (vs 1)
- Distance: 15cm from face (vs 30cm)
- Screen effects: More intense shake
- Audio: Distorted, layered screams
- After-image: Brief flash frames after
```

- [ ] **Step 5: Add comfort options**

```
Settings:
- Jumpscare Intensity (0-100%)
    → Affects: distance, duration, shake
- Reduced Screams (Boolean)
    → Lowers jumpscare audio volume
- Quick Death (Boolean)
    → Faster fade to game over
```

- [ ] **Step 6: Test**

1. Get jumpscared by each animatronic
2. Verify each is unique
3. Test Nightmare variants
4. Test comfort settings

- [ ] **Step 7: Commit**

```bash
git add .
git commit -m "Add jumpscare system with comfort options"
```

---

### Task 25: Create Main Menu

**Files:**
- Create: `Content/Maps/MainMenu.umap`
- Create: `Content/Blueprints/UI/WBP_MainMenu.uasset`

- [ ] **Step 1: Create menu level**

1. New Level → Empty
2. Save as `Content/Maps/MainMenu`
3. Add static camera looking at Freddy stage
4. Dim lighting, creepy atmosphere

- [ ] **Step 2: Create menu widget**

```
WBP_MainMenu Layout:
├── Title ("FNAF Plus VR")
├── ModeSelect
│   ├── Normal Mode (Button)
│   └── Nightmare Mode (Button)
├── NightSelect
│   ├── Night 1-5 (always available)
│   ├── Night 6 (locked/unlocked)
│   └── IMPOSSIBLE NIGHT (locked/unlocked)
├── Settings (Button)
├── Extras (locked/unlocked)
└── Quit (Button)
```

- [ ] **Step 3: Implement VR menu interaction**

```
In VR:
- Menu appears as 3D widget in world
- Player points with controller
- Trigger to select
- Grip to go back
```

- [ ] **Step 4: Implement settings menu**

```
Settings:
├── Comfort
│   ├── Vignette Strength
│   ├── Jumpscare Intensity
│   ├── Quick Death
│   └── Seated Height Calibration
├── Audio
│   ├── Master Volume
│   ├── Music Volume
│   └── Effects Volume
└── Graphics
    ├── Render Scale
    └── Shadow Quality
```

- [ ] **Step 5: Implement extras menu**

```
Extras (unlocked after IMPOSSIBLE NIGHT):
├── Concept Art
├── 3D Model Viewer
├── Dev Commentary
└── Credits
```

- [ ] **Step 6: Connect menu to game**

```
On Mode/Night Select:
    → Store selection in GameState
    → Open SecurityOffice level
    → Begin night
```

- [ ] **Step 7: Test**

1. Launch game
2. Navigate menu in VR
3. Start a night
4. Return to menu
5. Verify unlocks show correctly

- [ ] **Step 8: Commit**

```bash
git add .
git commit -m "Add main menu with VR interaction"
```

---

## Phase 9: Final Integration & Testing

### Task 26: Integration Testing

**Files:**
- N/A (testing)

- [ ] **Step 1: Complete playthrough Normal Mode**

Play through all 5 nights:
- Verify difficulty progression
- Note any bugs or balance issues
- Ensure all mechanics work together
- Test save/load between nights

- [ ] **Step 2: Complete playthrough Nightmare Mode**

Play through all 5 nights:
- Verify visual/audio differences
- Test enhanced jumpscares
- Verify increased difficulty feels fair

- [ ] **Step 3: Test Night 6**

- Verify unlock after Night 5
- Verify 50% starting power
- Verify extreme difficulty
- Ensure it's beatable

- [ ] **Step 4: Test IMPOSSIBLE NIGHT**

- Verify unlock after Night 6 Nightmare
- Test attempt tracking persistence
- Verify attempts 1-2 are impossible
- Verify attempts 3-7 are possible
- Verify window reset on failure
- If possible, complete a perfect run

- [ ] **Step 5: Document issues**

Create bug list:
- Critical (game-breaking)
- Major (affects gameplay significantly)
- Minor (polish issues)
- Enhancement (nice-to-have)

- [ ] **Step 6: Commit test results**

```bash
git add .
git commit -m "Complete integration testing"
```

---

### Task 27: Performance Optimization

**Files:**
- Various (optimization pass)

- [ ] **Step 1: Profile in VR**

Use Unreal's profiling tools:
- GPU profiler
- CPU profiler
- Memory usage

Target: Stable 90 FPS on recommended specs

- [ ] **Step 2: Optimize rendering**

Common optimizations:
- Reduce shadow quality in distance
- LODs for all meshes
- Texture streaming
- Cull distant objects

- [ ] **Step 3: Optimize Blueprints**

- Move expensive calculations off tick
- Use timers instead of tick where possible
- Cache references

- [ ] **Step 4: Test on minimum spec**

If possible, test on:
- RTX 2060
- i5-9400
- 16GB RAM

Verify 90 FPS is achievable

- [ ] **Step 5: Commit optimizations**

```bash
git add .
git commit -m "Performance optimization pass"
```

---

### Task 28: Final Polish

**Files:**
- Various

- [ ] **Step 1: Add loading screens**

- Create loading tips
- Add progress bar
- Themed to FNAF style

- [ ] **Step 2: Add achievements**

Internal achievement system:
- Complete each night
- Complete Nightmare mode
- TRUE SURVIVOR (IMPOSSIBLE NIGHT)
- Various challenges

- [ ] **Step 3: Add credits**

Credits screen:
- Your name
- Tools used (UE5, FModel)
- Original FNAF Plus credit
- Asset attribution

- [ ] **Step 4: Final build**

1. Package game for Windows
2. Test packaged build
3. Verify VR works in packaged version
4. Test on fresh system if possible

- [ ] **Step 5: Create README**

```
README.md:
- Installation instructions
- VR setup requirements
- Controls
- Known issues
- Credits
```

- [ ] **Step 6: Final commit**

```bash
git add .
git commit -m "Final polish and release build"
```

---

## Summary

This plan covers the complete implementation of FNAF Plus VR:

1. **Phase 1:** Project setup, asset extraction (Tasks 1-4)
2. **Phase 2:** Core VR framework (Tasks 5-7)
3. **Phase 3:** Security office (Tasks 8-11)
4. **Phase 4:** Camera/tablet system (Tasks 12-13)
5. **Phase 5:** Animatronic AI (Tasks 14-18)
6. **Phase 6:** Game loop (Tasks 19-20)
7. **Phase 7:** Nightmare & IMPOSSIBLE modes (Tasks 21-22)
8. **Phase 8:** Audio & polish (Tasks 23-25)
9. **Phase 9:** Final integration (Tasks 26-28)

Each task is self-contained with clear steps. Follow the TDD-like approach: implement, test in VR, commit frequently.

Good luck, and remember: **svært men fair**.
