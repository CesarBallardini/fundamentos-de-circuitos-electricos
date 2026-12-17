function ejemplo_4_17()
  % Ejemplo 4.17 (Alexander y Sadiku, 3.ª ed., sección 4.10, p. 158): resistencia desconocida con el puente equilibrado.
  % Equilibrio: R2/(R1 + R2) = Rx/(R3 + Rx), es decir Rx = R3 R2 / R1.
  % Respuesta del libro: Rx = 50 ohm.
  R1 = 500; R2 = 125; R3 = 200;
  Rx = R3 / R1 * R2;    % ecuación (4.30)
  printf('Rx = %.6g Ω\n', Rx);
  printf('v1/v = v2/v = %.6g\n', R2 / (R1 + R2));
end
