import React from "react";
import { Composition, registerRoot } from "remotion";
import { BridgeShort, BRIDGE_FRAMES } from "./videos/bridge/Bridge";
registerRoot(() => React.createElement(Composition as any, { id: "BridgeShort", component: BridgeShort, durationInFrames: BRIDGE_FRAMES, fps: 30, width: 1080, height: 1920 }));
