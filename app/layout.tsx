import type { Metadata } from 'next';

export const metadata: Metadata = {
  title: 'Meu App',
  description: 'Criado com Next.js',
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="pt-BR">
      <body>{children}</body>
    </html>
  );
}