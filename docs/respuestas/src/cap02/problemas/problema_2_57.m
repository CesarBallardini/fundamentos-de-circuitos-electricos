function problema_2_57()
  % Problema 2.57 (Alexander y Sadiku, 3.ª ed., sección 2.7): una escalera con lazos cruzados.
  % Análisis nodal inyectando 1 A entre A y la referencia; I = 20/Req (figura 2.121).
  % Nodos: A = 1, B = 2, C = 3, D = 4, E = 5, F = 6, H = 7; 0 = referencia.
  ramas = [1 2 2; 1 3 6; 2 4 1; 3 4 12; 3 5 8; 4 6 2; 5 6 4; 5 0 10; 6 7 3; 0 7 5];
  Req = 4 + req(ramas, 7, 1);
  printf('Req = %.6g Ω\n', Req);
  printf('I = %.6g A\n', 20 / Req);
end

function R = req(ramas, n, a)
  % Resistencia entre el nodo a y la referencia (0): tensión de a con 1 A inyectado en a (G v = i).
  % ramas: una fila por resistor, [nodo nodo R]; n: cantidad de nodos sin contar la referencia.
  G = zeros(n);
  for k = 1:size(ramas, 1)
    p = ramas(k, 1); q = ramas(k, 2); g = 1 / ramas(k, 3);
    if p > 0, G(p, p) = G(p, p) + g; end
    if q > 0, G(q, q) = G(q, q) + g; end
    if p > 0 && q > 0, G(p, q) = G(p, q) - g; G(q, p) = G(q, p) - g; end
  end
  i = zeros(n, 1);
  i(a) = 1;
  v = G \ i;
  R = v(a);
end
