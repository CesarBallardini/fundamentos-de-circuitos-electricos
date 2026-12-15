function problema_17_49()
  % Problema 17.49 (Alexander y Sadiku, 3.ª ed., sección 17.5): valor eficaz de la onda del problema 17.5.
  % Zrms exacto = sqrt((1 + 4)/2); con la serie, sqrt(a0^2 + sum(bn^2)/2).
  exacto = sqrt((1 + 4) / 2);
  n = 1:2:9;
  bn = 6 ./ (n * pi);
  estimado = sqrt((-0.5)^2 + sum(bn.^2) / 2);
  printf('a) Zrms = %s\n', texto(exacto));
  printf('b) Zrms con cd y n = 1, 3, 5, 7, 9 = %s\n', texto(estimado));
  printf('c) error = %s %%\n', texto(100 * (estimado / exacto - 1)));
end

function x = limpio(x)
  % Pone en cero los restos de redondeo (menos de 1e-12 de la escala) y quita el signo de los ceros.
  escala = max([1, abs(x(:)).']);
  re = real(x);
  im = imag(x);
  re(abs(re) < 1e-12 * escala) = 0;
  im(abs(im) < 1e-12 * escala) = 0;
  if all(im == 0)
    x = re + 0;
  else
    x = complex(re + 0, im + 0);
  end
end

function s = texto(x)
  % Números con 6 cifras separados por comas; un complejo se escribe a+bj.
  partes = cell(1, numel(x));
  for k = 1:numel(x)
    if imag(x(k)) == 0
      partes{k} = sprintf('%.6g', real(x(k)));
    else
      partes{k} = sprintf('%.6g%+.6gj', real(x(k)), imag(x(k)));
    end
  end
  s = strjoin(partes, ', ');
end
