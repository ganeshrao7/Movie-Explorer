import { render, screen } from "@testing-library/react";
import { describe, it, expect } from "vitest";
import "@testing-library/jest-dom";
import MoviesPage from "../MoviesPage";

describe("MoviesPage", () => {
  it("renders Movies heading", () => {
    render(<MoviesPage />);
    expect(screen.getByText(/Movies/i)).toBeInTheDocument();
  });
});
