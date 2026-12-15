function problema_3_88()
  % Problema 3.88 (Alexander y Sadiku, 3.ª ed., sección 3.9): ganancia con realimentación.
  % Con vs = 1 V: LCK en A, Io = (vA − vo/1000)/2k y vo = −40 Io · 10k (figura 3.124).
  vs = 1;   % V
  A = [1/200 + 1/100, 0,       1;          % nodo A
       1,             -1/1000, -2e3;       % Io = (vA − vo/1000)/2k
       0,             1,       40*10e3];   % salida: vo = −40 Io · 10k
  b = [vs/200; 0; 0];
  x = A \ b;
  vA = x(1); vo = x(2); Io = x(3);
  printf('vo/vs = %.6g\n', vo/vs);
end
