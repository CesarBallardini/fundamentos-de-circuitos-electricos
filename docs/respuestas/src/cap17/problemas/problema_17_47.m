function problema_17_47()
  % Problema 17.47 (Alexander y Sadiku, 3.ª ed., sección 17.5): corriente de 4 y −2 A sobre 2 kΩ: fracción de cd.
  % Irms^2 = (16 + 4)/2; cd = (4 - 2)/2.
  R = 2e3;
  p_total = R * (4^2 + 2^2) / 2;   % R Irms^2
  p_cd = R * ((4 - 2) / 2)^2;      % la cd de la corriente es su valor medio
  printf('P total = %s W\n', texto(p_total));
  printf('P cd = %s W\n', texto(p_cd));
  printf('fracción de cd = %s %%\n', texto(100 * p_cd / p_total));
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
