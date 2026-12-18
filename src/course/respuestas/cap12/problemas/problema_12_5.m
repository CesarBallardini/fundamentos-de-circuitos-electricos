function problema_12_5()
  % Problema 12.5 (Alexander y Sadiku, 3.ª ed., sección 12.2): tensiones de línea de una carga en estrella.
  % Fasores de pico: VAB = VAN - VBN, etc.; cada una como amplitud cos(ωt + fase).
  v = fasor(150, [32 -88 152]);               % VAN, VBN, VCN
  vl = v - v([2 3 1]);                        % VAB, VBC, VCA
  textos = cell(1, 3);
  for k = 1:3
    fase = mod(angle(vl(k)) * 180 / pi + 180, 360) - 180;
    if fase < 0, signo = '-'; else, signo = '+'; end
    if abs(fase) < 1e-9
      argumento = '\omega t';
    else
      argumento = ['\omega t ' signo ' ' sprintf('%.4g', abs(fase)) '^\circ'];
    end
    textos{k} = ['$' sprintf('%.4g', abs(vl(k))) '\cos(' argumento ')$'];
  end
  printf('vAB(t) = %s V\n', textos{1});
  printf('vBC(t) = %s V\n', textos{2});
  printf('vCA(t) = %s V\n', textos{3});
end

function z = fasor(modulo, angulo_grados)
  % El fasor de módulo y ángulo (en grados) dados; con un vector de ángulos, un fasor por ángulo.
  z = modulo * exp(1j * angulo_grados * pi / 180);
end
