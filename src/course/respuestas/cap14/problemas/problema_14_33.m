function problema_14_33()
  % Problema 14.33 (Alexander y Sadiku, 3.ª ed., sección 14.6): frecuencias de media potencia con Q = 120.
  % B = ω0/Q; ω1,2 = ∓B/2 + √(ω0² + (B/2)²), con ω0 = 6 × 10⁶ rad/s y Q = 120.
  omega0 = 6e6;
  Q = 120;
  B = omega0 / Q;
  raiz = sqrt(omega0^2 + (B / 2)^2);
  printf('B = %.6g rad/s\n', B);
  printf('ω1 = %.6g rad/s\n', raiz - B / 2);
  printf('ω2 = %.6g rad/s\n', raiz + B / 2);
end
