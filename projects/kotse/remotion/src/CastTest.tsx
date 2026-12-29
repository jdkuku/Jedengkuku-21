import { Audio } from "@remotion/media";
import { AbsoluteFill, staticFile } from "remotion";
import { World } from "./World";

/** All five characters with their props: 10 s, one shot. */
export const CastTest: React.FC<{ sound: boolean }> = ({ sound }) => {
  return (
    <AbsoluteFill>
      <World mode="group" />
      {sound ? (
        <Audio name="Musika at tunog" src={staticFile("audio/group.wav")} />
      ) : null}
    </AbsoluteFill>
  );
};
