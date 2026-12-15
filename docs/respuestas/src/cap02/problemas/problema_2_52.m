function problema_2_52()
  % Problema 2.52 (Alexander y Sadiku, 3.ª ed., sección 2.7): una red de resistores de 1 Ω.
  % Análisis nodal inyectando 1 A entre los terminales (figura 2.116).
  % Nodos: t1 = 1, A = 2, C = 3, D = 4, E = 5, F = 6, G = 7; t2 = 0 (referencia). Todos de 1 Ω.
  ramas = [1 2 1; 2 3 1; 2 4 1; 3 4 1; 3 5 1; 4 5 1; 4 6 1; 5 6 1; 5 7 1; 6 7 1; 0 6 1];
  printf('Req = %.6g Ω\n', req(ramas, 7, 1));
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
