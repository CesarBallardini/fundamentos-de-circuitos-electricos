function problema_17_64()
  % Problema 17.64 (Alexander y Sadiku, 3.ª ed., sección 17.6): espectros de (10/π)[1 + (1/2)cos 2πt + …].
  % An = |10/pi * k|; fase 180° si el término es negativo.
  k = [1, 1/2, 2/3, -2/15];   % factores de cada término, de n = 0 a 3
  printf('ω = %s rad/s\n', texto(2 * pi * (0:3)));
  printf('An = %s\n', texto(10 / pi * abs(k)));
  printf('φn = %s °\n', texto(180 * (k < 0)));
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
