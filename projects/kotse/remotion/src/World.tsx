import { useEffect, useLayoutEffect, useRef, useState } from "react";
import {
  AbsoluteFill,
  cancelRender,
  staticFile,
  useCurrentFrame,
  useDelayRender,
  useVideoConfig,
} from "remotion";

type WorldWindow = Window & {
  WORLD_QUERY?: string;
  ready?: boolean;
  renderFrame?: (frame: number) => boolean;
};

/** Hidden from the bundler: the world is plain three.js modules served from public/world. */
const importUrl = new Function("url", "return import(url)") as (
  url: string,
) => Promise<unknown>;

let loading: Promise<void> | null = null;

/** One world per browser tab. It draws into its own canvas, which every <World> then copies. */
const loadWorld = (mode: string, width: number, height: number) => {
  loading ??= (async () => {
    const w = window as WorldWindow;
    w.WORLD_QUERY = new URLSearchParams({
      mode,
      w: String(width),
      ar: String(width / height),
    }).toString();
    const canvas = document.createElement("canvas");
    canvas.id = "c";
    canvas.style.cssText = "position:fixed;left:-99999px;top:0";
    document.body.appendChild(canvas);
    const font = new FontFace(
      "Lilita",
      `url(${staticFile("world/LilitaOne.ttf")})`,
    );
    document.fonts.add(await font.load());
    await importUrl(
      new URL(staticFile("world/main.js"), window.location.href).href,
    );
    if (!w.ready || !w.renderFrame) throw new Error("The world did not start");
  })();
  return loading;
};

/** The three.js film: everything in it is a pure function of the Remotion frame. */
export const World: React.FC<{ mode: string }> = ({ mode }) => {
  const frame = useCurrentFrame();
  const { width, height } = useVideoConfig();
  const { delayRender, continueRender } = useDelayRender();
  const ref = useRef<HTMLCanvasElement>(null);
  const [ready, setReady] = useState(false);
  const [handle] = useState(() => delayRender("Building the three.js world"));

  useEffect(() => {
    loadWorld(mode, width, height)
      .then(() => setReady(true))
      .catch((err) => cancelRender(err));
  }, [mode, width, height]);

  useLayoutEffect(() => {
    if (!ready) return;
    (window as WorldWindow).renderFrame?.(frame);
    const world = document.getElementById("c") as HTMLCanvasElement;
    ref.current?.getContext("2d", { alpha: false })?.drawImage(world, 0, 0);
    continueRender(handle);
  }, [frame, ready, handle, continueRender]);

  return (
    <AbsoluteFill style={{ backgroundColor: "black" }}>
      <canvas ref={ref} width={width} height={height} />
    </AbsoluteFill>
  );
};
