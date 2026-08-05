import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { LoginForm } from "@/components/LoginForm";
import { AppShell } from "@/components/AppShell";
import * as api from "@/lib/api";

describe("LoginForm", () => {
  it("shows error on bad credentials", async () => {
    vi.spyOn(api, "login").mockRejectedValue(new Error("Invalid credentials"));
    const onSuccess = vi.fn();
    render(<LoginForm onSuccess={onSuccess} />);

    await userEvent.type(screen.getByLabelText(/username/i), "user");
    await userEvent.type(screen.getByLabelText(/password/i), "wrong");
    await userEvent.click(screen.getByRole("button", { name: /sign in/i }));

    expect(await screen.findByRole("alert")).toHaveTextContent(
      "Invalid username or password."
    );
    expect(onSuccess).not.toHaveBeenCalled();
  });
});

describe("AppShell", () => {
  it("shows kanban when authenticated", async () => {
    vi.spyOn(api, "fetchMe").mockResolvedValue("user");
    render(<AppShell />);

    expect(await screen.findByRole("heading", { name: "Kanban Studio" })).toBeInTheDocument();
    expect(screen.getAllByTestId(/column-/i)).toHaveLength(5);
  });
});
