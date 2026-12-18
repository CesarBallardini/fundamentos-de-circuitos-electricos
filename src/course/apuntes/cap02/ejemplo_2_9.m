function ejemplo_2_9()
  % Ejemplo 2.9 (Alexander y Sadiku, 3.ª ed., sección 2.6, pp. 47–48): resistencia equivalente (figura 2.34).
  % Nodos 1 = t (terminal superior), 2 = x, 3 = c, 4 = z, 5 = y; 0 = terminal inferior (referencia).
  % Se inyecta 1 A en t y se resuelve G v = i: v(t) en volts es R_eq en ohms.
  % Respuesta del libro: R_eq = 14.4 Ω.
  ramas = [1 2 4;   % t-x, 4 Ω
           2 3 1;   % x-c, 1 Ω
           3 5 5;   % c-y, 5 Ω
           2 4 2;   % x-z, 2 Ω
           4 5 6;   % z-y, 6 Ω
           4 5 3;   % z-y, 3 Ω
           5 0 8];  % y-referencia, 8 Ω
  G = zeros(5);
  for k = 1:size(ramas, 1)
    a = ramas(k, 1); b = ramas(k, 2); g = 1 / ramas(k, 3);
    if a > 0, G(a, a) = G(a, a) + g; end
    if b > 0, G(b, b) = G(b, b) + g; end
    if a > 0 && b > 0, G(a, b) = G(a, b) - g; G(b, a) = G(b, a) - g; end
  end
  i = [1; 0; 0; 0; 0];   % 1 A que entra por t
  v = G \ i;
  printf('R_eq = %.6g Ω\n', v(1));
end
