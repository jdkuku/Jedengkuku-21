import { Audio } from "@remotion/media";
import { AbsoluteFill, staticFile } from "remotion";
import { World } from "./World";

/** The whole film: 133 shots, timed to the voice. */
export const Kotse: React.FC<{ sound: boolean }> = ({ sound }) => {
  return (
    <AbsoluteFill>
      <World mode="story" />
      {sound ? (
        <Audio
          name="Boses, musika at tunog"
          src={staticFile("audio/kotse.wav")}
        />
      ) : null}
    </AbsoluteFill>
  );
};
