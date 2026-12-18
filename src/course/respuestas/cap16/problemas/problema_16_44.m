function problema_16_44()
  % Problema 16.44 (Alexander y Sadiku, 3.ª ed., sección 16.5): ecuaciones de estado de la red de 16.2.
  R1 = 2; R2 = 4; L = 1; Cap = 1 / 8;
  ki = R1 * R2 / (R1 + R2); kv = R1 / (R1 + R2);   % vx = ki iL + kv vC
  A = [-ki / L, -kv / L; ki / (R2 * Cap), (kv - 1) / (R2 * Cap)];
  B = [1 / L; 0];
  C = [ki, kv];
  D = 0;
  [num, den] = transferencia(A, B, C, 0);
  num = 4 * num;
  den = conv(den, [1 0]);                          % Y = 4H/s
  printf('A = %s\n', matriz_tex(A));
  printf('B = %s\n', matriz_tex(B));
  printf('C = %s\n', matriz_tex(C));
  printf('D = %s\n', matriz_tex(D));
  printf('autovalores = %s\n', autovalores_texto(A));
  printf('vx(t) = %s V\n', '$4 - 4e^{-1.333t}\cos(0.9428t)$');
  printf('vx(0.5 s) = %.6g V\n', inversa(num, den, 0.5));
end

function f = inversa(num, den, t)
  % Valor en t > 0 de la inversa de N(s)/D(s), por fracciones parciales (sin los impulsos de la parte entera).
  % residue da los residuos r y los polos p; un polo repetido aparece seguido, con r/(s - p)^m para
  % m = 1, 2, ..., que en el tiempo es r t^(m-1)/(m-1)! e^(pt).
  [r, p] = residue(num, den);
  f = 0;
  m = 1;
  for k = 1:numel(p)
    if k > 1 && abs(p(k) - p(k - 1)) < 1e-6 * max(1, abs(p(k)))
      m = m + 1;
    else
      m = 1;
    end
    f = f + r(k) * t^(m - 1) / factorial(m - 1) * exp(p(k) * t);
  end
  f = real(f);
end

function t = numero(x)
  % Un número con 4 cifras significativas, como en la página de respuestas (0 si es un residuo de redondeo).
  if abs(x) < 1e-12
    t = '0';
  else
    t = sprintf('%.4g', x);
  end
end

function t = matriz_tex(m)
  % La matriz en KaTeX, fila por fila.
  % (Las filas se unen sin strjoin, que tomaría la barra invertida del separador como un escape.)
  t = '$\begin{bmatrix}';
  for i = 1:size(m, 1)
    if i > 1
      t = [t, ' \\ '];
    end
    t = [t, strjoin(arrayfun(@numero, m(i, :), 'UniformOutput', false), ' & ')];
  end
  t = [t, '\end{bmatrix}$'];
end

function t = autovalores_texto(a)
  % Los autovalores de A, ordenados por parte real y luego imaginaria; un par complejo como -1 ± j2.
  e = eig(a);
  [~, k] = sortrows(round([real(e), imag(e)] * 1e12) / 1e12);
  e = e(k);
  textos = {};
  for z = e.'
    if abs(imag(z)) < 1e-12
      textos{end + 1} = numero(real(z));
    elseif imag(z) > 0
      textos{end + 1} = [numero(real(z)), ' ± j', numero(imag(z))];
    end
  end
  t = strrep(strjoin(textos, ', '), '-', '−');
end

function [num, den] = transferencia(a, b, c, d)
  % N(s) y D(s) de c (sI - A)^-1 b + d, con A de 2x2: adj(sI - A) = sI + A - tr(A) I y det = s^2 - tr(A) s + det A.
  den = [1, -trace(a), det(a)];
  m = a - trace(a) * eye(2);
  num = [0, c * b, c * m * b] + d * den;
end
