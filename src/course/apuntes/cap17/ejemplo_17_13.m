function ejemplo_17_13()
  % Ejemplo 17.13 (Alexander y Sadiku, 3.ª ed., sección 17.7, pp. 791–792): Fourier de una respuesta transitoria.
  % Thevenin 6 sen(200 pi t) V y 0.5 ohm; i = Im [sen th e^(-t/tau) - cos(200 pi t + 90 - th)].
  % Respuesta del libro: amplitud 9.549 mA, tau = 2 s.
  w = 200 * pi; R = 0.5; L = 1;   % Thevenin visto desde la bobina: 6 sen(w t) V y 0.5 ohm
  im = 6 / hypot(R, w * L);       % amplitud de la corriente de régimen [A]
  theta = atan2(w * L, R);
  tau = L / R;
  t0 = 0.09; t1 = 0.1;            % el último período simulado
  cd = im * sin(theta) * tau * (exp(-t0 / tau) - exp(-t1 / tau)) / (t1 - t0);
  printf('I amplitud = %s mA\n', texto(im * 1e3));
  printf('τ = %s s\n', texto(tau));
  printf('cd del último período = %s mA\n', texto(cd * 1e3));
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
