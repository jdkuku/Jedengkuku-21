import { Audio } from "@remotion/media";
import {
  AbsoluteFill,
  Easing,
  Interactive,
  interpolate,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { World } from "./World";

/** Opens from black and closes to black. */
const Fade: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  return (
    <Interactive.Div
      name="Fade"
      style={{
        position: "absolute",
        inset: 0,
        backgroundColor: "black",
        opacity: interpolate(
          frame,
          [0, 0.4 * fps, durationInFrames - 0.5 * fps, durationInFrames - 1],
          [1, 0, 0, 1],
          { easing: Easing.inOut(Easing.quad) },
        ),
      }}
    />
  );
};

export const ActingTest: React.FC<{ sound: boolean }> = ({ sound }) => {
  return (
    <AbsoluteFill>
      <World mode="test" />
      <Fade />
      {sound ? (
        <Audio name="Musika at tunog" src={staticFile("audio/test.wav")} />
      ) : null}
    </AbsoluteFill>
  );
};
