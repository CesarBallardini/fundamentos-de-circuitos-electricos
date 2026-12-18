function problema_16_47()
  % Problema 16.47 (Alexander y Sadiku, 3.ª ed., sección 16.5): la red de 16.45 con las corrientes como salidas.
  R = 2; Cap = 0.25; L = 1;
  A = [-1 / (R * Cap), 1 / Cap; -1 / L, 0];
  B = [1 / (R * Cap), 0; 1 / L, -1 / L];
  C = [-1 / R, 1; 0, 1];
  D = [1 / R, 0; 0, 0];
  printf('A = %s\n', matriz_tex(A));
  printf('B = %s\n', matriz_tex(B));
  printf('C = %s\n', matriz_tex(C));
  printf('D = %s\n', matriz_tex(D));
  printf('autovalores = %s\n', autovalores_texto(A));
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
