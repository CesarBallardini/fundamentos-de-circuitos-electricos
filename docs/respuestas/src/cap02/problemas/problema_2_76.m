function problema_2_76()
  % Problema 2.76 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): un divisor de ocho salidas.
  % Análisis nodal inyectando 1 A en a, con b como referencia (figura 2.136).
  ramas = ramas_divisor(2);
  printf('Rab = %.6g Ω\n', req(ramas, max(max(ramas(:, 1:2))), 1));
end

function ramas = ramas_divisor(niveles)
  % Ramas [nodo nodo R] del divisor de resistores de 1 Ω; el nodo 1 es a, el 0 es b (referencia).
  ramas = [1 2 1];   % a - n
  hojas = 2;
  ultimo = 2;
  for k = 1:niveles
    nuevas = [];
    for h = hojas
      p = ultimo + 1; q = ultimo + 2; ultimo = q;
      ramas = [ramas; h p 1; h q 1; p q 1];
      nuevas = [nuevas p q];
    end
    hojas = nuevas;
  end
  for h = hojas
    s = ultimo + 1; i = ultimo + 2; ultimo = i;
    ramas = [ramas; h s 1; h i 1; s i 1; s 0 1; i 0 1];
  end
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
