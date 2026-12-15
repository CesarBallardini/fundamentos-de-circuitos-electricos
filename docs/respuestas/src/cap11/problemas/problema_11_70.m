function problema_11_70()
  % Problema 11.70 (Alexander y Sadiku, 3.ª ed., sección 11.8): capacitor para fp unitario.
  % Q = |S| sen θ; C = Q/(ωVrms²).
  Q = 880 * sin(acos(0.8));
  printf('Qc = %.6g VAR\n', Q);
  printf('C = %.6g F\n', Q / (2 * pi * 50 * 220^2));
end
