function problema_17_48()
  % Problema 17.48 (Alexander y Sadiku, 3.ª ed., sección 17.5): corriente con armónicas en 100 µF ∥ 2 kΩ: v(t) y P.
  % Vn = In R/(1 + j w R C); P = (V0^2 + sum(|Vn|^2)/2)/R.
  R = 2e3; C = 100e-6;
  a = [20e-3 16e-3 12e-3];   % amplitudes [A]
  w = [0 10 20];             % rad/s
  th = [0 45 -60];           % fases [°]
  v = a * R ./ (1 + 1j * w * R * C) .* exp(1j * th * pi / 180);
  texto_v = sprintf('%.4g + %.4g cos(10t − %.2f°) + %.4g cos(20t − %.2f°)', real(v(1)), abs(v(2)), ...
                    -angle(v(2)) * 180 / pi, abs(v(3)), -angle(v(3)) * 180 / pi);
  printf('a) v(t) = %s V\n', texto_v);
  printf('V0, V1, V2 = %s V\n', texto([real(v(1)) v(2) v(3)]));
  printf('b) P = %s W\n', texto((real(v(1))^2 + (abs(v(2))^2 + abs(v(3))^2) / 2) / R));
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
