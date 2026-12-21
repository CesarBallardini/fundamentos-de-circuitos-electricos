function propio_3_5()
  % Ejemplo propio 3.5 (apuntes del capítulo 3, sección 3.6): red de tres barras armada por inspección.
  % G·v = i por inspección; después se abre la línea 1-3: G' = G − g·e·eᵀ, con g = 0.25 S y e = (1, 0, −1).
  % Resultado de los apuntes: v1 = 44.44 V, v2 = 35.56 V, v3 = 31.11 V; pérdidas 87.90 W.
  % Sin la línea 1-3: v1 = 55.56 V, v2 = 41.11 V, v3 = 25.56 V; pérdidas 152.7 W.
  g12 = 1/2; g13 = 1/4; g23 = 1/5;   % líneas, S
  G = [g12 + g13 + 1/20, -g12,             -g13;               % barra 1
       -g12,             g12 + g23 + 1/10, -g23;               % barra 2
       -g13,             -g23,             g13 + g23 + 1/5];   % barra 3
  i = [10; 0; 2];
  v = G \ i;
  e = [1; 0; -1];
  w = (G - g13*(e*e')) \ i;   % sin la línea 1-3
  printf('v1 = %.6g V\n', v(1));
  printf('v2 = %.6g V\n', v(2));
  printf('v3 = %.6g V\n', v(3));
  printf('I12 = %.6g A\n', g12*(v(1) - v(2)));
  printf('I13 = %.6g A\n', g13*(v(1) - v(3)));
  printf('I23 = %.6g A\n', g23*(v(2) - v(3)));
  printf('Plineas = %.6g W\n', g12*(v(1) - v(2))^2 + g13*(v(1) - v(3))^2 + g23*(v(2) - v(3))^2);
  printf('v1 sin 1-3 = %.6g V\n', w(1));
  printf('v2 sin 1-3 = %.6g V\n', w(2));
  printf('v3 sin 1-3 = %.6g V\n', w(3));
  printf('I12 sin 1-3 = %.6g A\n', g12*(w(1) - w(2)));
  printf('I23 sin 1-3 = %.6g A\n', g23*(w(2) - w(3)));
  printf('Plineas sin 1-3 = %.6g W\n', g12*(w(1) - w(2))^2 + g23*(w(2) - w(3))^2);
end
