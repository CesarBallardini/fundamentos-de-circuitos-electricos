function problema_9_78()
  % Problema 9.78 (Alexander y Sadiku, 3.ª ed., sección 9.8): una bobina compensada con un capacitor y un resistor.
  % Yeq = 1/R + 1/(8 + j(6 - X)) = 0.2 S real: X = 6 Ω y 1/R = 0.2 - 0.125 S.
  X = 6;   % anula la parte imaginaria de la rama serie: 8 + j(6 - X) = 8 Ω
  R = 1 / real(1 / 5 - 1 / (8 + 1j * (6 - X)));
  printf('R = %.6g Ω\n', R);
  printf('X = %.6g Ω\n', X);
end
