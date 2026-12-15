function problema_17_65()
  % Problema 17.65 (Alexander y Sadiku, 3.ª ed., sección 17.6): espectros de una serie de n impares.
  % An fase phi_n = 20/(n pi)^2 + j 3/(n pi), n impar.
  T = pi;   % período [s]
  c0 = 0;   % valor medio (cd)
  cn = @(n) (20 ./ (n * pi).^2 + 3j ./ (n * pi)) / 2 .* mod(n, 2);   % coeficientes complejos (n >= 1)
  c = cn([1 3 5 7 9]);
  amplitudes = limpio(2 * abs(c));
  fase = limpio(angle(c) * 180 / pi);
  fase(amplitudes == 0) = 0;   % sin amplitud, la fase no está definida
  printf('An (n = 1, 3, 5, 7, 9) = %s\n', texto(amplitudes));
  printf('φn (n = 1, 3, 5, 7, 9) = %s °\n', texto(fase));
  printf('An = %s\n', '$\sqrt{\dfrac{400}{n^4\pi^4} + \dfrac{9}{n^2\pi^2}}$');
  printf('φn = %s\n', '$\tan^{-1}\dfrac{3n\pi}{20}$');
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
