function ejemplo_2_11()
  % Ejemplo 2.11 (Alexander y Sadiku, 3.ª ed., sección 2.6, pp. 49–50): conductancia equivalente (figura 2.40).
  % Nodos a y m, con b como referencia: 6 S de a a b, 5 S de a a m, 8 S y 12 S de m a b.
  % Respuesta del libro: G_eq = 10 S (R_eq = 0.1 Ω).
  G = [6 + 5, -5;           % nodo a
       -5,    5 + 8 + 12];  % nodo m
  v = G \ [1; 0];           % 1 A que entra por a
  printf('G_eq = %.6g S\n', 1 / v(1));
  printf('R_eq = %.6g Ω\n', v(1));
end
