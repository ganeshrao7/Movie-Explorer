export default function EmptyState({ message }: { message: string }) {
  return (
    <div
      role="status"
      className="text-center text-gray-500 py-12"
    >
      {message}
    </div>
  );
}
