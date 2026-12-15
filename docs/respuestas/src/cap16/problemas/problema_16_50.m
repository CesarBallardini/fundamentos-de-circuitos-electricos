function problema_16_50()
  % Problema 16.50 (Alexander y Sadiku, 3.ª ed., sección 16.5): estado de una ecuación diferencial de tercer orden.
  a2 = 6; a1 = 11; a0 = 6;         % y(3) + a2 y'' + a1 y' + a0 y = z (y(3): derivada tercera)
  A = [0, 1, 0; 0, 0, 1; -a0, -a1, -a2];
  B = [0; 0; 1];
  C = [1, 0, 0];
  D = 0;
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
