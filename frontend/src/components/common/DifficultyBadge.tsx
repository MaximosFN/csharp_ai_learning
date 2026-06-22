export function DifficultyBadge({ difficulty }: { difficulty: string }) {
  const labels: Record<string, string> = {
    beginner: 'Beginner',
    intermediate: 'Intermediate',
    advanced: 'Advanced',
    expert: 'Expert',
  };
  const classes: Record<string, string> = {
    beginner: 'badge-beginner',
    intermediate: 'badge-intermediate',
    advanced: 'badge-advanced',
    expert: 'badge-expert',
  };

  return (
    <span className={classes[difficulty] || 'badge'}>
      {labels[difficulty] || difficulty}
    </span>
  );
}
