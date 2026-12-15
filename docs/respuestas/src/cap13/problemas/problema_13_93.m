function problema_13_93()
  % Problema 13.93 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): conexiones de cuatro devanados.
  % Serie opuesta de los secundarios: 32 - 18 V; serie aditiva: 32 + 18 V.
  a = sprintf(['%d V con 110 V: primarios en paralelo (a con d, b con c); ' ...
               'f unido con h y salida entre e y g (32 − 18)'], 32 - 18);
  b = sprintf(['%d V con 220 V: primarios en serie (b unido con d, entrada entre a y c); ' ...
               'f unido con g y salida entre e y h (32 + 18)'], 32 + 18);
  printf('a) = %s\n', a);
  printf('b) = %s\n', b);
end
