import { Composition, Still } from "remotion";
import { CastSheet } from "./CastSheet";
import { Palay } from "./Palay";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition
        id="Palay"
        component={Palay}
        durationInFrames={10460}
        fps={30}
        width={1920}
        height={1080}
        defaultProps={{ sound: "audio/palay.wav", captions: true }}
      />
      <Composition
        id="Opening"
        component={Palay}
        durationInFrames={1073}
        fps={30}
        width={1920}
        height={1080}
        defaultProps={{ sound: "audio/opening.wav", captions: true }}
      />
      <Still id="CastSheet" component={CastSheet} width={1920} height={1080} />
    </>
  );
};
