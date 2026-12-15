function ejemplo_16_11()
  % Ejemplo 16.11 (Alexander y Sadiku, 3.ª ed., sección 16.5, p. 734): modelo de estado con dos entradas y dos salidas.
  % Estado [v; i], entradas [vs; vi], salidas [vo; io]: cada magnitud es una fila de coeficientes sobre [v i vs vi].
  % Respuesta del libro: A = [-2 -1; 2 -4], B = [1 1; 4 0], C = [-2/3 -2/3; 1/3 0], D = [2/3 0; 0 -1/3].
  R1 = 1; R2 = 2; R3 = 3; L = 1 / 6; Cap = 1 / 3;
  I4 = eye(4);                         % coeficientes sobre [v i vs vi]
  v = I4(1, :); i = I4(2, :); vs = I4(3, :); vi = I4(4, :);
  v1 = (vs / R1 + v / R2 - i) / (1 / R1 + 1 / R2);   % LCK en el nodo 1
  vo = v1 - v;
  io = (v - vi) / R3;
  dv = (vo / R2 - io) / Cap;
  di = v1 / L;
  A = [dv(1:2); di(1:2)]; B = [dv(3:4); di(3:4)];
  C = [vo(1:2); io(1:2)]; D = [vo(3:4); io(3:4)];
  printf('A = %s\n', matriz_texto(A));
  printf('B = %s\n', matriz_texto(B));
  printf('C = %s\n', matriz_texto(C));
  printf('D = %s\n', matriz_texto(D));
end

function t = matriz_texto(m)
  % Texto de una matriz, fila por fila: [-4 4; -2 0].
  t = '[';
  for i = 1:size(m, 1)
    if i > 1
      t = [t, '; '];
    end
    for j = 1:size(m, 2)
      if j > 1
        t = [t, ' '];
      end
      t = [t, sprintf('%g', round(m(i, j) * 1e9) / 1e9 + 0)];
    end
  end
  t = [t, ']'];
end
