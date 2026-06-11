import { render, screen } from "@testing-library/react";
import EditorPage from "../app/editor/page";

test("renders code editor page", () => {
  render(<EditorPage />);

  expect(
    screen.getByText("Code Editor")
  ).toBeInTheDocument();
});