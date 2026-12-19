// rebuild in zig

const std = @import("std");

const Carte = struct {
    numero: []const u8,
    caracteristiques: [4]usize,
};

const couleurs = [_]i16{ 0, 1, 2 };
const formes = [_]i16{ 3, 4, 5 };
const remplissages = [_]i16{ 6, 7, 8 };
const nombre = [_]i16{ 9, 10, -1 };

var total_set: u8 = 0;
var nb_jeu_execute: u8 = 0;

pub fn un_set(carte1:i32, carte2:i32, carte3:i32) void{
    
    for (0..4) |i|{
    
        const somme:i32 = (carte1[1][i] + carte2[1][i] + carte3[1][i]);
        std.debug.print("s : ", .{somme});
    }

}





pub fn main() !void {
    var gpa: std.heap.DebugAllocator(.{}) = .init;
    defer _ = gpa.deinit();
    const allocator = gpa.allocator();

    var cartes: std.ArrayList(Carte) = .empty;
    defer {
        for (cartes.items) |carte| allocator.free(carte.numero);
        cartes.deinit(allocator); 
    }
 

    for (0..2) |_| { 
        for (0..3) |a| {
            for (0..3) |b| {
                for (0..3) |c| {
                    for (0..3) |d| {
                        const numero = try std.fmt.allocPrint(allocator, "{d}{d}{d}{d}", .{
                            couleurs[a], formes[b], remplissages[c], nombre[d],
                        });
                        errdefer allocator.free(numero);

                        try cartes.append(allocator, .{
                            .numero = numero,
                            .caracteristiques = .{ a, b, c, d },
                        });
                    }
                }
            }
        }
    
        std.debug.print("Nombre total de cartes : {d}\n", .{cartes.items.len});



    var threaded: std.Io.Threaded = .init_single_threaded;
    const io = threaded.io(); 

    
    var seed: u64 = undefined;
    io.random(std.mem.asBytes(&seed));

    var prng = std.Random.DefaultPrng.init(seed);
    const rand = prng.random();

    rand.shuffle(Carte, cartes.items);
    const tirage = cartes.items[0..12];

    for (tirage) |carte| {
        std.debug.print("{s}\n", .{carte.numero});
    }
        

    




    }

    std.debug.print("test\n", .{});





}
