// @vitest-environment jsdom
import { afterEach, expect, it, vi } from "vitest"
import { cleanup, fireEvent, render, screen, within } from "@testing-library/react"
import { QueryClient, QueryClientProvider } from "@tanstack/react-query"
import { MemoryRouter } from "react-router"
import { apiClient } from "@/api/index"
import { officesFromApi } from "@/api/types"
import { PublicOfficesView } from "../public-offices-view"

afterEach(() => { cleanup(); vi.restoreAllMocks() })

function show() {
  const client = new QueryClient({ defaultOptions: { queries: { retry: false, gcTime: 0 } } })
  render(<QueryClientProvider client={client}><MemoryRouter><PublicOfficesView /></MemoryRouter></QueryClientProvider>)
}

it("offers acquired body and historical term choices independently of returned members", async () => {
  const read = vi.spyOn(apiClient, "publicOffices").mockResolvedValue(officesFromApi({
    coverage_status: "partial", members: [], scopes: [{ scope: "fixture", institution: "Fixture council" }],
    choices: [{ scope: "fixture", body: "body:committee", institution: "Fixture committee", term: "2020", role: "member" }],
    truncated: true, diagnosis: [],
  }))
  show()
  await screen.findAllByText("Fixture council")
  const body = screen.getByLabelText("Body")
  fireEvent.change(body, { target: { value: "body:committee" } })
  fireEvent.change(screen.getByLabelText("Term"), { target: { value: "2020" } })
  const bodyOptions = document.getElementById(body.getAttribute("list")!)!
  expect(within(bodyOptions).getByText("Fixture committee")).toBeTruthy()
  fireEvent.click(screen.getByRole("button", { name: "Apply filters" }))
  expect(read).toHaveBeenLastCalledWith({ body: "body:committee", term: "2020" })
  fireEvent.click(screen.getByRole("button", { name: "Clear" }))
  expect((body as HTMLInputElement).value).toBe("")
  expect((screen.getByLabelText("Term") as HTMLInputElement).value).toBe("")
})

it("shows distinct office episodes with body, role and evidence", async () => {
  vi.spyOn(apiClient, "publicOffices").mockResolvedValue(officesFromApi({
    coverage_status: "partial", scopes: [], choices: [], truncated: false, diagnosis: [],
    members: ["chair", "member"].map((role) => ({
      external_id: "same-person", membership_key: role, name: "Fixture Person", body_name: "Fixture body",
      role, term: "2020", evidence_url: "https://example.org/official-roster", evidence_hash: "abc",
    })),
  }))
  show()
  await screen.findAllByText("Fixture Person")
  expect(screen.getAllByText("Fixture body")).toHaveLength(2)
  expect(screen.getByText("chair")).toBeTruthy()
  expect(screen.getAllByRole("link", { name: "Official source" })).toHaveLength(2)
})

it("keeps missing body coverage visible even when no member loaded", async () => {
  vi.spyOn(apiClient, "publicOffices").mockResolvedValue(officesFromApi({
    scopes: [], members: [], choices: [], bodies: [{ scope: "fixture", institution: "Missing committee", body: "committee", role: "chair", term: "2020", status: "partial", acquired: 1, loaded: 0, failed_rows: 1, diagnosis: ["Episode not loaded"] }],
  }))
  show()
  const coverage = await screen.findByRole("region", { name: "Body coverage" })
  expect(within(coverage).getByText("Missing committee")).toBeTruthy()
  expect(within(coverage).getByText("chair")).toBeTruthy()
  expect(within(coverage).getByText("Episode not loaded")).toBeTruthy()
})

it("shows bounded body metadata as incomplete even when member response is not truncated", async () => {
  vi.spyOn(apiClient, "publicOffices").mockResolvedValue(officesFromApi({
    scopes: [], members: [], choices: [], bodies: [], metadata_truncated: true, truncated: false,
  }))
  show()
  expect(await screen.findByText("Body coverage and suggestions are truncated; additional acquired bodies or terms may be missing.")).toBeTruthy()
})

it("distinguishes group membership from office coverage with otherwise identical keys", async () => {
  const errors = vi.spyOn(console, "error").mockImplementation(() => {})
  vi.spyOn(apiClient, "publicOffices").mockResolvedValue(officesFromApi({
    scopes: [], choices: [], members: [],
    bodies: ["office", "group"].map((membership_kind) => ({
      scope: "fixture", body: "same-body", institution: "Same body", role: "member", term: "2025", membership_kind,
    })),
  }))
  show()
  const coverage = await screen.findByRole("region", { name: "Body coverage" })
  expect(within(coverage).getByText("office")).toBeTruthy()
  expect(within(coverage).getByText("group")).toBeTruthy()
  expect(errors).not.toHaveBeenCalled()
})

it("displays legacy office and explicit group member types without changing source roles", async () => {
  vi.spyOn(apiClient, "publicOffices").mockResolvedValue(officesFromApi({
    scopes: [], choices: [], bodies: [], members: [
      { membership_key: "legacy", name: "Legacy Member", role: "Source role" },
      { membership_key: "group", name: "Group Member", role: "Source group role", membership_kind: "group" },
    ],
  }))
  show()
  const members = await screen.findByRole("region", { name: "Roster members" })
  expect(await within(members).findByText("office")).toBeTruthy()
  expect(within(members).getByText("group")).toBeTruthy()
  expect(within(members).getByText("Source group role")).toBeTruthy()
})
