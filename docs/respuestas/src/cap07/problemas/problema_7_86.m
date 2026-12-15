function problema_7_86()
  % Problema 7.86 (Alexander y Sadiku, 3.ª ed., sección 7.9): duración del pulso de una soldadora.
  factor = log(12 / (12 - 8));
  printf('t mínimo = %.6g s\n', 100e3 * 2e-6 * factor);
  printf('t máximo = %.6g s\n', 1e6 * 2e-6 * factor);
end
