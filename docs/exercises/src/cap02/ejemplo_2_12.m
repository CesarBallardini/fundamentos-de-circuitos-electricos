function varargout = ejemplo_2_12()
  % Ejemplo 2.12 (Alexander y Sadiku, 3.a ed., seccion 2.6): serie, paralelo y divisores (figura 2.42).
  % Planteo MNA del circuito original: incognitas [vs; va; iV]; vo = va, io = vo/3.
  % Respuesta del libro: vo = 4 V, io = 4/3 A, potencia en el resistor de 3 ohm: 5.333 W.
  A = [ 1/4, -1/4,            1;    % nodo s
       -1/4,  1/4 + 1/6 + 1/3, 0;    % nodo a
        1,    0,              0];   % fuente: vs = 12
  b = [0; 0; 12];
  x = A \ b;
  vs = x(1); va = x(2); iV = x(3);
  vo = va; io = vo/3;
  P = [(vs - va)^2/4, va^2/6, va^2/3, vs*iV];
  % Reduccion: 6 || 3 = 2 ohm, divisor de tension y divisor de corriente.
  Rp = 6*3/(6 + 3);
  vo_div = Rp/(Rp + 4)*12;
  io_div = 6/(6 + 3)*12/(4 + Rp);
  r = struct('A', A, 'b', b, 'vo', vo, 'io', io, 'vo_div', vo_div, 'io_div', io_div, ...
             'P', P, 'sumaP', sum(P));
  if nargout > 0
    varargout{1} = r;
  else
    printf('vo = %.4f V\nio = %.4f A\nP(3 ohm) = %.4f W\n', vo, io, P(3));
    printf('Suma de potencias absorbidas: %.2e W\n', r.sumaP);
  end
end

%!test
%! r = ejemplo_2_12();
%! assert(r.vo, 4, 1e-12);
%! assert(r.io, 4/3, 1e-12);
%! assert(r.P(3), 16/3, 1e-12);
%! assert([r.vo_div, r.io_div], [r.vo, r.io], 1e-12);
%! assert(r.sumaP, 0, 1e-9);
