import { Composition } from "remotion";
import { ActingTest } from "./ActingTest";
import { CastTest } from "./CastTest";
import { Kotse } from "./Kotse";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition
        id="Kotse"
        component={Kotse}
        durationInFrames={10203}
        fps={30}
        width={1920}
        height={1080}
        defaultProps={{ sound: true }}
      />
      <Composition
        id="ActingTest"
        component={ActingTest}
        durationInFrames={555}
        fps={30}
        width={1920}
        height={1080}
        defaultProps={{ sound: true }}
      />
      <Composition
        id="CastTest"
        component={CastTest}
        durationInFrames={300}
        fps={30}
        width={1920}
        height={1080}
        defaultProps={{ sound: true }}
      />
    </>
  );
};
