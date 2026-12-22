function problema_de_practica_4_17()
  % Problema de práctica 4.17 (Alexander y Sadiku, 3.ª ed., sección 4.10, p. 159): medir con el puente equilibrado.
  % Rx = R3·R2/R1 con R1 = R3 = 1 kΩ y R2 = 3.2 kΩ (figura 4.63).
  % Respuesta del libro: Rx = 3.2 kΩ.
  r1 = 1; r2 = 3.2; r3 = 1;   % kΩ
  printf('Rx = %.6g kΩ\n', r3 / r1 * r2);
  printf('v1/v = v2/v = %.6g\n', r2 / (r1 + r2));
end
