function problema_14_36()
  % Problema 14.36 (Alexander y Sadiku, 3.ª ed., sección 14.6): RLC en paralelo desde su admitancia en resonancia.
  % R = 1/Y, C = Q/(ω0R), L = 1/(ω0²C), B = ω0/Q; ω1,2 = ∓B/2 + √(ω0² + (B/2)²).
  Y = 25e-3;
  Q = 80;
  omega0 = 2e5;
  R = 1 / Y;
  C = Q / (omega0 * R);
  B = omega0 / Q;
  raiz = sqrt(omega0^2 + (B / 2)^2);
  printf('R = %.6g Ω\n', R);
  printf('L = %.6g H\n', 1 / (omega0^2 * C));
  printf('C = %.6g F\n', C);
  printf('B = %.6g rad/s\n', B);
  printf('ω1 = %.6g rad/s\n', raiz - B / 2);
  printf('ω2 = %.6g rad/s\n', raiz + B / 2);
end
