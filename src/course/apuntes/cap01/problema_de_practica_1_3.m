function problema_de_practica_1_3()
  % Problema de práctica 1.3 (Alexander y Sadiku, 3.ª ed., sección 1.3, p. 9): la carga de una corriente por tramos.
  % Q = ∫ i dt entre 0 y 2 s, con i = 2 A en 0 < t < 1 s e i = 2t^2 A en t > 1 s.
  % Respuesta del libro: Q = 6.667 C.
  q1 = 2 * (1 - 0);                 % tramo constante, C
  primitiva = @(t) 2 * t.^3 / 3;    % ∫ 2t^2 dt
  q2 = primitiva(2) - primitiva(1); % tramo cuadrático, C
  printf('Q = %.6g C\n', q1 + q2);
end
