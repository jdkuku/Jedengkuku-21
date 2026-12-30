import { Audio } from "@remotion/media";
import { AbsoluteFill, staticFile } from "remotion";
import { Captions } from "./Captions";
import { World } from "./World";

export type FilmProps = {
  /** The voice with music and sound effects in public/audio, or null for a silent picture. */
  sound: string | null;
  captions: boolean;
};

/** The film: the three.js world, the captions and the sound on one timeline, timed to the voice. */
export const Palay: React.FC<FilmProps> = ({ sound, captions }) => {
  return (
    <AbsoluteFill>
      <World mode="story" />
      {captions ? <Captions /> : null}
      {sound ? (
        <Audio name="Boses, musika at tunog" src={staticFile(sound)} />
      ) : null}
    </AbsoluteFill>
  );
};
