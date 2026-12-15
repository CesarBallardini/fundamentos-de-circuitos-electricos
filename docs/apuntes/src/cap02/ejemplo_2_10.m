function ejemplo_2_10()
  % Ejemplo 2.10 (Alexander y Sadiku, 3.ª ed., sección 2.6, pp. 48–49): R_ab con un cruce (figura 2.37).
  % Nodos 1 = a, 2 = c, 3 = d, 4 = e (entre 1 Ω y 5 Ω); 0 = b (referencia).
  % Se inyecta 1 A en a y se resuelve G v = i: v(a) en volts es R_ab en ohms.
  % Respuesta del libro: R_ab = 11.2 Ω.
  ramas = [1 2 10;   % a-c
           2 3 1;    % c-d
           3 4 1;    % d-e
           4 0 5;    % e-b
           2 0 3;    % c-b
           3 0 4;    % d-b
           2 0 6;    % c-b, cruzado
           3 0 12];  % d-b, cruzado
  G = zeros(4);
  for k = 1:size(ramas, 1)
    a = ramas(k, 1); b = ramas(k, 2); g = 1 / ramas(k, 3);
    if a > 0, G(a, a) = G(a, a) + g; end
    if b > 0, G(b, b) = G(b, b) + g; end
    if a > 0 && b > 0, G(a, b) = G(a, b) - g; G(b, a) = G(b, a) - g; end
  end
  v = G \ [1; 0; 0; 0];
  printf('R_ab = %.6g Ω\n', v(1));
end
