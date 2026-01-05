import type { ReactNode } from "react";
import Navbar from "./Navbar";

export default function PageContainer({ children }: { children: ReactNode }) {
  return (
    <>
      <Navbar />
      <main className="max-w-7xl mx-auto p-6">{children}</main>
    </>
  );
}
