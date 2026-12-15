function problema_2_53()
  % Problema 2.53 (Alexander y Sadiku, 3.ª ed., sección 2.7): una delta y un triángulo de resistores.
  % a: delta A-P-Q a estrella y serie-paralelo. b: análisis nodal inyectando 1 A (figura 2.117).
  [r_A, r_P, r_Q] = delta_a_estrella(10, 60, 30);   % Ra = P-Q, Rb = Q-A, Rc = A-P
  r_PQ = 1 / (1 / (r_P + 40) + 1 / (r_Q + 50));
  % b) nodos: a = 1, L = 2, R = 3, BR = 4, M = 5; b = 0 (referencia). Todos de 30 Ω.
  ramas = [1 2 30; 2 0 30; 1 3 30; 3 4 30; 0 5 30; 5 4 30; 2 3 30; 2 5 30; 3 5 30];
  printf('a) Rab = %.6g Ω\n', 20 + r_A + r_PQ + 80);
  printf('b) Rab = %.6g Ω\n', req(ramas, 5, 1));
end

function [r1, r2, r3] = delta_a_estrella(ra, rb, rc)
  % Estrella equivalente a la delta: R1 = Rb Rc/(Ra + Rb + Rc), etc. (Ra es el lado opuesto al terminal 1).
  suma = ra + rb + rc;
  r1 = rb * rc / suma;
  r2 = rc * ra / suma;
  r3 = ra * rb / suma;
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
