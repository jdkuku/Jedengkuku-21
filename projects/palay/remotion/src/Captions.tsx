import {
  Easing,
  Interactive,
  interpolate,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import captions from "./captions.json";

/** One line low in the picture; the word that is being spoken is yellow. The times come from the voice (../captions_lines.py). */
export const Captions: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const time = frame / fps;
  const line = captions.find((l) => time >= l.words[0].start && time < l.end);
  if (!line) return null;
  const from = line.words[0].start * fps;
  const spoken = line.words.filter((w) => w.start <= time).length - 1;
  return (
    <Interactive.Div
      name="Captions"
      style={{
        position: "absolute",
        left: 0,
        right: 0,
        top: 916,
        textAlign: "center",
        whiteSpace: "pre",
        fontFamily: "Lilita",
        fontSize: 78,
        lineHeight: 1.3,
        letterSpacing: 1,
        color: "white",
        WebkitTextStroke: "14px #0c0c10",
        paintOrder: "stroke fill",
        strokeLinejoin: "round",
        textShadow: "3px 5px 0 rgba(0, 0, 0, 0.45)",
        scale: interpolate(frame, [from, from + 0.09 * fps], [0.9, 1], {
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
          easing: Easing.out(Easing.quad),
        }),
      }}
    >
      {line.words.map((w, i) => (
        <span key={w.start} style={{ color: i === spoken ? "#ffd83f" : "white" }}>
          {w.text}
          {i < line.words.length - 1 ? " " : ""}
        </span>
      ))}
    </Interactive.Div>
  );
};
