import { AbsoluteFill } from "remotion";
import { World } from "./World";

/** Who stands where in web/sheet.js, in pixels. */
const names: [name: string, x: number][] = [
  ["Mang Nestor", 218],
  ["Aling Tess", 462],
  ["Bong", 702],
  ["Mang Tonio", 960],
  ["Rico", 1216],
  ["Lola Puring", 1470],
  ["Lito", 1702],
];

/** The cast in the new world, one picture. */
export const CastSheet: React.FC = () => {
  return (
    <AbsoluteFill>
      <World mode="sheet" />
      {names.map(([name, x]) => (
        <div
          key={name}
          style={{
            position: "absolute",
            left: x - 200,
            width: 400,
            top: 950,
            textAlign: "center",
            fontFamily: "Lilita",
            fontSize: 44,
            color: "white",
            WebkitTextStroke: "9px #0c0c10",
            paintOrder: "stroke fill",
            strokeLinejoin: "round",
          }}
        >
          {name}
        </div>
      ))}
    </AbsoluteFill>
  );
};
