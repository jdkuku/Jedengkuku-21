import { Composition } from "remotion";
import { ActingTest } from "./ActingTest";

export const RemotionRoot: React.FC = () => {
  return (
    <Composition
      id="ActingTest"
      component={ActingTest}
      durationInFrames={555}
      fps={30}
      width={1920}
      height={1080}
      defaultProps={{ sound: true }}
    />
  );
};
