function problema_17_43()
  % Problema 17.43 (Alexander y Sadiku, 3.ª ed., sección 17.5): valores eficaces y potencia con armónicas de 60π y 120π.
  % V1 = 20/45° + 10/-45° (misma frecuencia); P = V0 I0 + Re(V1 conj(I1))/2.
  v1 = 20 * exp(1j * 45 * pi / 180) + 10 * exp(-1j * 45 * pi / 180);   % fasor de 60 pi rad/s
  i1 = 4 * exp(1j * 10 * pi / 180);
  printf('V1 (60π rad/s) = %s V\n', texto(v1));
  printf('a) Vrms = %s V\n', texto(sqrt(30^2 + abs(v1)^2 / 2)));
  printf('b) Irms = %s A\n', texto(sqrt(6^2 + (4^2 + 2^2) / 2)));
  printf('c) P = %s W\n', texto(30 * 6 + 0.5 * real(v1 * conj(i1))));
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
