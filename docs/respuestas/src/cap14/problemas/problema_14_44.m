function problema_14_44()
  % Problema 14.44 (Alexander y Sadiku, 3.ª ed., sección 14.6): resistencia de entrada en la resonancia.
  % ω0 = 1/√(LC − R²C²) con R = 0.1 Ω; Zen = 1/Y con Y = 1/1 + 1/(jωL) + 1/(0.1 + 1/(jωC)).
  R1 = 1;
  L = 20e-3;
  C = 9e-6;
  R2 = 0.1;
  omega0 = 1 / sqrt(L * C - R2^2 * C^2);
  s = 1i * omega0;
  Y = 1 / R1 + 1 / (s * L) + 1 / (R2 + 1 / (s * C));
  printf('ω0 = %.6g rad/s\n', omega0);
  printf('Zen(ω0) = %.6g Ω\n', real(1 / Y));
end
