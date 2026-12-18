function ejemplo_16_10()
  % Ejemplo 16.10 (Alexander y Sadiku, 3.ª ed., sección 16.5, p. 733): modelo de estado de un circuito de segundo orden.
  % Estado x = [v; i]: dv/dt = -v/(RC) + i/C, di/dt = -v/L + vs/L, ix = v/R; H = C (sI - A)^-1 B.
  % Respuesta del libro: A = [-4 4; -2 0], B = [0; 2], C = [1 0], H(s) = 8/(s^2 + 4s + 8).
  R = 1; Cap = 0.25; L = 0.5;
  A = [-1 / (R * Cap), 1 / Cap; -1 / L, 0];
  B = [0; 1 / L];
  C = [1 / R, 0];
  [num, den] = transferencia(A, B, C, 0);
  printf('A = %s\n', matriz_texto(A));
  printf('B = %s\n', matriz_texto(B));
  printf('C = %s\n', matriz_texto(C));
  printf('H(s) = %s\n', cociente_texto(num, den));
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

function t = poli_texto(c)
  % Texto de un polinomio (coeficientes en potencias decrecientes de s): [2 12 1] da 2s^2 + 12s + 1.
  grado = numel(c) - 1;
  t = '';
  for k = 1:numel(c)
    x = round(c(k) * 1e9) / 1e9 + 0;
    if x == 0
      continue
    end
    p = grado - k + 1;
    modulo = sprintf('%g', abs(x));
    if p == 0
      cuerpo = modulo;
    else
      if strcmp(modulo, '1')
        modulo = '';
      end
      if p == 1
        cuerpo = [modulo, 's'];
      else
        cuerpo = sprintf('%ss^%d', modulo, p);
      end
    end
    if isempty(t)
      if x < 0
        t = ['-', cuerpo];
      else
        t = cuerpo;
      end
    elseif x < 0
      t = [t, ' - ', cuerpo];
    else
      t = [t, ' + ', cuerpo];
    end
  end
  if isempty(t)
    t = '0';
  end
end

function t = cociente_texto(num, den)
  % N/D, con paréntesis en los polinomios de más de un término.
  partes = {poli_texto(num), poli_texto(den)};
  for k = 1:2
    if any(partes{k} == ' ')
      partes{k} = ['(', partes{k}, ')'];
    end
  end
  t = [partes{1}, '/', partes{2}];
end

function [num, den] = transferencia(a, b, c, d)
  % N(s) y D(s) de c (sI - A)^-1 b + d, con A de 2x2: adj(sI - A) = sI + A - tr(A) I y det = s^2 - tr(A) s + det A.
  den = [1, -trace(a), det(a)];
  m = a - trace(a) * eye(2);
  num = [0, c * b, c * m * b] + d * den;
end
