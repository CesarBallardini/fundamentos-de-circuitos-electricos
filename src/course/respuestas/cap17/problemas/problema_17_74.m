function problema_17_74()
  % Problema 17.74 (Alexander y Sadiku, 3.ª ed., sección 17.8): corriente con armónicas de 100π y 200π rad/s.
  % I1 = 8 - 6j, I2 = -4 + 3j; P = 2 (16 + (|I1|^2 + |I2|^2)/2).
  i1 = 8 - 6j;    % an - j bn de 100 pi rad/s
  i2 = -4 + 3j;   % an - j bn de 200 pi rad/s
  texto_i = sprintf('4 + %.4g cos(100πt − %.2f°) + %.4g cos(200πt + %.2f°)', abs(i1), -angle(i1) * 180 / pi, ...
                    abs(i2), angle(i2) * 180 / pi);
  printf('a) i(t) = %s A\n', texto_i);
  printf('b) P = %s W\n', texto(2 * (4^2 + (abs(i1)^2 + abs(i2)^2) / 2)));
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
